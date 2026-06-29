import sys
import json
from compliance_agent import ComplianceAuditClient

def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
        
    print("=== Compliance and Policy Audit Agent Example ===")
    client = ComplianceAuditClient()
    
    dirty_policy = (
        "Privacy Policy:\n"
        "We collect cookies to track logins and secure accounts. We store email addresses."
    )
    
    result = client.audit_policy(dirty_policy, regulations=["GDPR", "CCPA"])
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
