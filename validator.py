import re
import dns.resolver
import smtplib
import socket
import time
from datetime import datetime

try:
    from email_validator import validate_email, EmailNotValidError
    HAS_EMAIL_VALIDATOR = True
except ImportError:
    HAS_EMAIL_VALIDATOR = False

# SMTP Configuration
SMTP_TIMEOUT = 12

# Error codes
SMTP_ERROR_CODES = {
    450: ('temporary', 'Mailbox unavailable'),
    451: ('temporary', 'Local error'),
    452: ('temporary', 'Too many connections'),
    550: ('permanent', 'User does not exist'),
    551: ('permanent', 'User not local'),
    552: ('permanent', 'Mailbox full'),
    553: ('permanent', 'Invalid mailbox'),
    554: ('permanent', 'Transaction failed'),
}

# Role-based email prefixes
ROLE_BASED_PREFIXES = {
    'admin', 'info', 'support', 'sales', 'contact', 'help',
    'webmaster', 'postmaster', 'noreply', 'no-reply', 'abuse',
    'hostmaster', 'root', 'newsletter', 'marketing', 'service',
    'team', 'hello', 'feedback', 'billing', 'enquiry', 'inquiry'
}

# Common free email providers
FREE_EMAIL_PROVIDERS = {
    'gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com',
    'aol.com', 'icloud.com', 'mail.com', 'zoho.com',
    'protonmail.com', 'gmx.com', 'yandex.com', 'mail.ru'
}

# Disposable domains (hardcoded - no API dependency)
DISPOSABLE_DOMAINS = {
    'tempmail.com', '10minutemail.com', 'guerrillamail.com',
    'mailinator.com', 'throwaway.email', 'temp-mail.org',
    'fakeinbox.com', 'trashmail.com', 'yopmail.com', 'maildrop.cc',
    'getnada.com', 'tempm.com', 'spamgourmet.com', 'mintemail.com',
    'mytrashmail.com', 'mailnesia.com', 'trillian.im', 'getairmail.com',
    'anonymousemail.me', 'sharklasers.com', 'guerrillamail.net',
    'spam4.me', 'grr.la', 'mailcatch.com', 'emailondeck.com',
    'throwawaymail.com', 'guerrillamail.biz', 'guerrillamail.de',
    'mailexpire.com', '10minutemail.net', 'mailmetrash.com',
    'tempinbox.com', 'mohmal.com', 'meltmail.com', 'dispostable.com',
    'mailbox.in.ua', 'moakt.com', 'sneakemail.com', 'anonbox.net',
    'mailforspam.com', 'mt2015.com', 'mail-temporaire.fr',
    'jetable.org', 'mytemp.email', 'mailtemp.net'
}

def validate_syntax_enhanced(email):
    """RFC 5322 validation if available, else fallback to regex."""
    if HAS_EMAIL_VALIDATOR:
        try:
            valid = validate_email(email, check_deliverability=False)
            return True, valid.normalized, None
        except Exception as e:
            return False, None, str(e)
    else:
        # Fallback regex
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(pattern, email):
            return True, email.lower(), None
        return False, None, "Invalid email format"

def is_disposable(domain):
    """Check if domain is disposable."""
    return domain.lower() in DISPOSABLE_DOMAINS

def is_role_based(local_part):
    """Check if email is role-based."""
    local_clean = re.sub(r'[-_.+].*', '', local_part.lower())
    return local_clean in ROLE_BASED_PREFIXES

def is_free_provider(domain):
    """Check if domain is free provider."""
    return domain.lower() in FREE_EMAIL_PROVIDERS

def check_dns_mx(domain):
    """Check MX records for domain."""
    try:
        mx_records = dns.resolver.resolve(domain, 'MX')
        mx_hosts = sorted(
            [(r.preference, str(r.exchange).rstrip('.')) for r in mx_records],
            key=lambda x: x[0]
        )
        
        # Check SPF
        has_spf = False
        try:
            spf_records = dns.resolver.resolve(domain, 'TXT')
            for rdata in spf_records:
                if 'v=spf1' in str(rdata):
                    has_spf = True
                    break
        except:
            pass
        
        return True, [host for _, host in mx_hosts], False, has_spf
        
    except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
        try:
            dns.resolver.resolve(domain, 'A')
            return True, [domain], True, False
        except:
            pass
    except:
        pass
    
    return False, [], False, False

def verify_smtp(email, mx_hosts):
    """SMTP verification with error classification."""
    if not mx_hosts:
        return None, "No mail servers found", 'unknown'
    
    last_error = None
    last_error_type = 'unknown'
    
    for mx_host in mx_hosts[:3]:
        try:
            server = smtplib.SMTP(timeout=SMTP_TIMEOUT)
            server.connect(mx_host, 25)
            server.helo('verify.example.com')
            server.mail('verify@example.com')
            code, message = server.rcpt(email)
            server.quit()
            
            if code in SMTP_ERROR_CODES:
                error_type, error_msg = SMTP_ERROR_CODES[code]
            else:
                error_type = 'unknown'
                error_msg = f'SMTP code {code}'
            
            if code == 250:
                return True, "✓ Mailbox verified", 'none'
            elif code == 251:
                return True, "✓ Mailbox verified (will forward)", 'none'
            elif code >= 400 and code < 500:
                last_error = f"Temporary: {error_msg}"
                last_error_type = 'temporary'
                continue
            elif code >= 500 and code < 600:
                return False, f"✗ {error_msg}", 'permanent'
            else:
                last_error = error_msg
                last_error_type = error_type
                
        except smtplib.SMTPServerDisconnected:
            last_error = "Server disconnected"
            last_error_type = 'temporary'
        except smtplib.SMTPConnectError:
            last_error = "Could not connect"
            last_error_type = 'temporary'
        except socket.timeout:
            last_error = f"Connection timeout ({SMTP_TIMEOUT}s)"
            last_error_type = 'temporary'
        except ConnectionRefusedError:
            last_error = "Port 25 blocked"
            last_error_type = 'temporary'
        except Exception as e:
            last_error = f"Network error"
            last_error_type = 'temporary'
            continue
    
    return None, last_error or "SMTP verification failed", last_error_type

def get_risk_score(result):
    """Calculate risk score (0-100)."""
    if not result.get('valid_syntax', False):
        return 100
    if not result.get('valid_domain', False):
        return 95
    
    score = 0
    if result.get('is_disposable', False):
        score += 80
    if result.get('deliverable') == False:
        score += 85 if result.get('error_type') == 'permanent' else 50
    if result.get('is_role_based', False):
        score += 25
    if result.get('deliverable') is None and result.get('valid_domain'):
        score += 40 if result.get('error_type') == 'temporary' else 55
    if result.get('is_free_provider', False):
        score += 10
    if not result.get('has_spf', False) and result.get('valid_domain'):
        score += 5
    if result.get('using_a_record', False):
        score += 15
    
    if result.get('deliverable') == True:
        score = max(0, score - 70)
    
    return min(100, max(0, score))

def validate_single_email(email, level):
    """Main validation function."""
    result = {
        'email': email,
        'status': 'invalid',
        'message': '',
        'valid_syntax': False,
        'valid_domain': False,
        'deliverable': None,
        'is_disposable': False,
        'is_role_based': False,
        'is_free_provider': False,
        'has_spf': False,
        'using_a_record': False,
        'error_type': 'unknown',
        'risk_score': 100,
        'normalized_email': email
    }
    
    # Step 1: Syntax validation
    is_valid, normalized, error_msg = validate_syntax_enhanced(email)
    if not is_valid:
        result['message'] = f"Invalid syntax"
        return result
    
    result['valid_syntax'] = True
    result['normalized_email'] = normalized
    
    try:
        local, domain = normalized.split('@')
    except:
        result['message'] = "Invalid email format"
        return result
    
    # Step 2: Email characteristics
    result['is_disposable'] = is_disposable(domain)
    result['is_role_based'] = is_role_based(local)
    result['is_free_provider'] = is_free_provider(domain)
    
    if result['is_disposable']:
        result['status'] = 'risky'
        result['message'] = "⚠ Disposable email"
        result['risk_score'] = 85
        return result
    
    # Step 3: DNS/MX check
    has_mx, mx_hosts, using_a_record, has_spf = check_dns_mx(domain)
    result['valid_domain'] = has_mx
    result['using_a_record'] = using_a_record
    result['has_spf'] = has_spf
    
    if not has_mx:
        result['message'] = "✗ Domain not found"
        result['risk_score'] = 95
        return result
    
    if using_a_record:
        result['message'] = "⚠ Non-standard mail setup"
        result['status'] = 'risky'
    
    # Step 4: SMTP verification
    deliverable, smtp_msg, error_type = verify_smtp(normalized, mx_hosts)
    result['deliverable'] = deliverable
    result['error_type'] = error_type
    
    if deliverable is True:
        result['status'] = 'valid'
        result['message'] = smtp_msg
    elif deliverable is False:
        result['status'] = 'invalid'
        result['message'] = smtp_msg
    else:
        result['status'] = 'unknown'
        result['message'] = f"⚠ {smtp_msg}"
    
    result['risk_score'] = get_risk_score(result)
    return result
