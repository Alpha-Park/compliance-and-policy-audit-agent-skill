import os
from typing import List, Dict, Any, Optional

class ComplianceAuditClient:
    """
    Client SDK to check agreements and user policies against GDPR/CCPA criteria.
    """
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("COMPLIANCE_API_KEY")
        self.mock_mode = self.api_key is None or self.api_key == "mock"

    def audit_policy(self, policy_text: str, regulations: List[str]) -> Dict[str, Any]:
        """
        Scans policy text for essential regulatory keyword blocks.
        """
        text_lower = policy_text.lower()
        missing = []
        suggestions = []
        
        if "gdpr" in [r.lower() for r in regulations]:
            if "right to be forgotten" not in text_lower and "delete my data" not in text_lower:
                missing.append("Right to be Forgotten / Data Erasure Clause")
                suggestions.append("Users retain the right to request deletion of all personal records. Contact privacy@domain.com to initiate.")
                
        if "ccpa" in [r.lower() for r in regulations]:
            if "do not sell my info" not in text_lower:
                missing.append("Do Not Sell My Personal Information Link/Clause")
                suggestions.append("We do not sell user personal data. California residents may opt-out by visiting the 'Do Not Sell My Info' settings dashboard.")

        return {
            "compliance_status": {
                "is_compliant": len(missing) == 0,
                "missing_clauses": missing,
                "suggested_clauses": suggestions
            }
        }
