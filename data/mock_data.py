import pandas as pd
from datetime import datetime, timedelta
import random

def get_mock_governance_data():
    """Generate mock governance data for the AI system"""
    
    # AI System Information
    system_info = {
        "system_name": "Patient Intake Assistant",
        "business_owner": "Dr. Sarah Chen",
        "ai_use_case": "Patient intake, symptom collection, and appointment routing",
        "model_provider": "OpenAI",
        "model_version": "GPT-4",
        "data_sources": "Patient-provided information, electronic health records, appointment data",
        "intended_users": "Healthcare providers, clinical staff",
        "ai_outputs": "Structured patient data, symptom summaries, appointment suggestions",
        "human_involvement": "Required for escalation and complex cases",
        "deployment_environment": "HIPAA-compliant cloud",
        "risk_level": "Medium",
        "last_assessment": "2026-08-01"
    }
    
    # Governance Controls
    controls_data = [
        {
            "id": "C001",
            "control_name": "Human Oversight",
            "requirement": "Define escalation process for AI-generated outputs requiring human review",
            "status": "Missing",
            "risk_priority": "High",
            "evidence_count": 0
        },
        {
            "id": "C002",
            "control_name": "Data Provenance",
            "requirement": "Document data sources, transformations, and lineage",
            "status": "Complete",
            "risk_priority": "High",
            "evidence_count": 3
        },
        {
            "id": "C003",
            "control_name": "Model Validation",
            "requirement": "Provide validation evidence for model performance",
            "status": "Partial",
            "risk_priority": "High",
            "evidence_count": 1
        },
        {
            "id": "C004",
            "control_name": "Change Control",
            "requirement": "Document process for model version changes",
            "status": "Missing",
            "risk_priority": "High",
            "evidence_count": 0
        },
        {
            "id": "C005",
            "control_name": "Audit Logging",
            "requirement": "Record all AI system activities and decisions",
            "status": "Complete",
            "risk_priority": "Medium",
            "evidence_count": 4
        },
        {
            "id": "C006",
            "control_name": "Output Monitoring",
            "requirement": "Continuously review AI outputs for quality",
            "status": "Partial",
            "risk_priority": "Medium",
            "evidence_count": 1
        },
        {
            "id": "C007",
            "control_name": "Incident Escalation",
            "requirement": "Define process for AI-related incident reporting",
            "status": "Missing",
            "risk_priority": "Medium",
            "evidence_count": 0
        },
        {
            "id": "C008",
            "control_name": "Data Privacy",
            "requirement": "Ensure patient data privacy compliance",
            "status": "Complete",
            "risk_priority": "High",
            "evidence_count": 3
        },
        {
            "id": "C009",
            "control_name": "Performance Monitoring",
            "requirement": "Track AI system performance metrics",
            "status": "Partial",
            "risk_priority": "Medium",
            "evidence_count": 2
        },
        {
            "id": "C010",
            "control_name": "Documentation",
            "requirement": "Maintain comprehensive AI system documentation",
            "status": "Complete",
            "risk_priority": "Medium",
            "evidence_count": 4
        },
        {
            "id": "C011",
            "control_name": "Security Controls",
            "requirement": "Implement appropriate security measures",
            "status": "Complete",
            "risk_priority": "High",
            "evidence_count": 3
        },
        {
            "id": "C012",
            "control_name": "Ethics Review",
            "requirement": "Conduct ethics review for AI system",
            "status": "Partial",
            "risk_priority": "Low",
            "evidence_count": 1
        },
        {
            "id": "C013",
            "control_name": "Training Requirements",
            "requirement": "Define user training requirements",
            "status": "Missing",
            "risk_priority": "Medium",
            "evidence_count": 0
        },
        {
            "id": "C014",
            "control_name": "Quality Assurance",
            "requirement": "Establish QA processes for AI outputs",
            "status": "Complete",
            "risk_priority": "High",
            "evidence_count": 2
        }
    ]
    controls_df = pd.DataFrame(controls_data)
    
    # Evidence Records
    evidence_data = [
        {
            "id": "E001",
            "evidence_name": "Data Sources Documentation",
            "control_id": "C002",
            "control_name": "Data Provenance",
            "status": "Available",
            "date": "2026-07-15",
            "owner": "Data Governance",
            "notes": "Complete data lineage documented"
        },
        {
            "id": "E002",
            "evidence_name": "Model Validation Report",
            "control_id": "C003",
            "control_name": "Model Validation",
            "status": "Available",
            "date": "2026-07-20",
            "owner": "AI Engineering",
            "notes": "Validation against test dataset"
        },
        {
            "id": "E003",
            "evidence_name": "Audit Log Implementation",
            "control_id": "C005",
            "control_name": "Audit Logging",
            "status": "Available",
            "date": "2026-07-10",
            "owner": "Engineering",
            "notes": "Audit logging implemented and tested"
        },
        {
            "id": "E004",
            "evidence_name": "Patient Privacy Policy",
            "control_id": "C008",
            "control_name": "Data Privacy",
            "status": "Available",
            "date": "2026-07-01",
            "owner": "Compliance",
            "notes": "Privacy policy updated for AI"
        },
        {
            "id": "E005",
            "evidence_name": "System Documentation",
            "control_id": "C010",
            "control_name": "Documentation",
            "status": "Available",
            "date": "2026-07-25",
            "owner": "Technical Writer",
            "notes": "Complete system documentation"
        },
        {
            "id": "E006",
            "evidence_name": "Security Assessment",
            "control_id": "C011",
            "control_name": "Security Controls",
            "status": "Available",
            "date": "2026-07-18",
            "owner": "Security Team",
            "notes": "Security controls verified"
        },
        {
            "id": "E007",
            "evidence_name": "QA Framework",
            "control_id": "C014",
            "control_name": "Quality Assurance",
            "status": "Available",
            "date": "2026-07-28",
            "owner": "QA Team",
            "notes": "QA framework established"
        },
        {
            "id": "E008",
            "evidence_name": "Ethics Review Report",
            "control_id": "C012",
            "control_name": "Ethics Review",
            "status": "Available",
            "date": "2026-07-22",
            "owner": "Ethics Committee",
            "notes": "Preliminary ethics review completed"
        },
        {
            "id": "E009",
            "evidence_name": "Output Monitoring Framework",
            "control_id": "C006",
            "control_name": "Output Monitoring",
            "status": "Available",
            "date": "2026-08-01",
            "owner": "Clinical Operations",
            "notes": "Monitoring framework in development"
        },
        {
            "id": "E010",
            "evidence_name": "Performance Metrics",
            "control_id": "C009",
            "control_name": "Performance Monitoring",
            "status": "Available",
            "date": "2026-07-30",
            "owner": "Data Science",
            "notes": "Initial performance metrics collected"
        }
    ]
    evidence_df = pd.DataFrame(evidence_data)
    
    # Audit Trail
    audit_data = [
        {
            "timestamp": "2026-08-12 14:32:00",
            "action": "Control Updated",
            "control_name": "Human Oversight",
            "status_change": "Missing to Partial",
            "user": "Admin"
        },
        {
            "timestamp": "2026-08-12 14:18:00",
            "action": "Evidence Added",
            "control_name": "Model Validation",
            "status_change": "Evidence uploaded",
            "user": "AI Engineering"
        },
        {
            "timestamp": "2026-08-12 13:54:00",
            "action": "Risk Classification Updated",
            "control_name": "System Risk",
            "status_change": "Medium to High",
            "user": "AI Governance"
        },
        {
            "timestamp": "2026-08-11 16:20:00",
            "action": "Control Status Changed",
            "control_name": "Data Privacy",
            "status_change": "Partial to Complete",
            "user": "Compliance"
        },
        {
            "timestamp": "2026-08-11 11:45:00",
            "action": "Evidence Reviewed",
            "control_name": "System Documentation",
            "status_change": "Verified",
            "user": "Reviewer"
        },
        {
            "timestamp": "2026-08-10 09:15:00",
            "action": "New Evidence Uploaded",
            "control_name": "Security Controls",
            "status_change": "Evidence added",
            "user": "Security Team"
        },
        {
            "timestamp": "2026-08-09 15:30:00",
            "action": "Gap Identified",
            "control_name": "Training Requirements",
            "status_change": "Missing control",
            "user": "AI Governance"
        }
    ]
    audit_df = pd.DataFrame(audit_data)
    
    # Calculate metrics
    total_controls = len(controls_df)
    complete_controls = len(controls_df[controls_df['status'] == 'Complete'])
    partial_controls = len(controls_df[controls_df['status'] == 'Partial'])
    missing_controls = len(controls_df[controls_df['status'] == 'Missing'])
    
    high_risk_items = len(controls_df[controls_df['risk_priority'] == 'High'])
    medium_risk_items = len(controls_df[controls_df['risk_priority'] == 'Medium'])
    low_risk_items = len(controls_df[controls_df['risk_priority'] == 'Low'])
    
    governance_score = round((complete_controls / total_controls) * 100, 1)
    
    priority_actions = controls_df[controls_df['status'].isin(['Missing', 'Partial'])].sort_values(
        ['risk_priority', 'status'], ascending=[False, True]
    ).head(5)[['control_name', 'risk_priority', 'status', 'requirement']].to_dict('records')
    
    return {
        "system_info": system_info,
        "controls_df": controls_df,
        "evidence_df": evidence_df,
        "audit_df": audit_df,
        "total_controls": total_controls,
        "complete_controls": complete_controls,
        "partial_controls": partial_controls,
        "missing_controls": missing_controls,
        "high_risk_items": high_risk_items,
        "medium_risk_items": medium_risk_items,
        "low_risk_items": low_risk_items,
        "governance_score": governance_score,
        "priority_actions": priority_actions
    }

def get_governance_report(data):
    """Generate structured governance report data"""
    report = {
        "system_name": data["system_info"]["system_name"],
        "business_owner": data["system_info"]["business_owner"],
        "use_case": data["system_info"]["ai_use_case"],
        "model_provider": data["system_info"]["model_provider"],
        "risk_level": data["system_info"]["risk_level"],
        "governance_score": data["governance_score"],
        "total_controls": data["total_controls"],
        "complete_controls": data["complete_controls"],
        "partial_controls": data["partial_controls"],
        "missing_controls": data["missing_controls"],
        "controls": data["controls_df"].to_dict('records'),
        "priority_actions": data["priority_actions"],
        "generated_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return report  