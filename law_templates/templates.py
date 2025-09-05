LEGAL_TEMPLATES = {
    'rent_notice': {
        'name': 'Rent Payment Notice',
        'description': 'Notice for rent payment default',
    'template': '''
{{landlord_full_name}}
{{landlord_address_contact}}

Date: {{notice_date}}

To,
{{tenant_full_name}}
{{tenant_address}}

Subject: **Notice for Payment of Rent Due**

Dear {{tenant_full_name}},

This is to formally notify you that the rent payment for the premises located at **{{tenant_address}}**, which you occupy under the lease agreement dated **{{lease_start_date}}** (Ref: {{lease_reference_number}}), has not been received.

- **Rent Due Amount:** {{rent_due_amount}}
- **Rent Period:** {{rent_due_period}}
- **Due Date for Payment:** {{rent_due_date}}

As per the lease terms, you are hereby required to remit the above payment within **{{grace_period}}** days of receiving this notice.

Failure to make the payment within the stipulated time may result in **{{legal_warning}}** in accordance with applicable laws.

Kindly treat this matter as urgent and make the payment immediately to avoid further action.

Sincerely,
{{landlord_full_name}}
{{landlord_signature}}
    ''',
        'fields': {
            'landlord_full_name': "Landlord’s Full Name",
            'landlord_address_contact': "Landlord’s Address & Contact Info",
            'tenant_full_name': "Tenant’s Full Name",
            'tenant_address': "Tenant’s Address (rented premises)",
            'lease_start_date': "Lease/Agreement Start Date",
            'lease_reference_number': "Lease/Agreement Reference Number (if any)",
            'rent_due_amount': "Rent Due Amount",
            'rent_due_date': "Due Date for Payment",
            'rent_due_period': "Period for which rent is due (e.g., May 2025)",
            'grace_period': "Grace Period (if applicable)",
            'legal_warning': "Warning of Legal Action/Eviction if unpaid",
            'notice_date': "Date of Notice",
            'landlord_signature': "Signature / Digital Signature of Landlord"
        }
    },
    'employment_termination': {
        'name': 'Employment Termination Notice',
        'description': 'Notice for employment termination',
    'template': '''
{{employer_company_name}}
{{employer_address_contact}}

Date: {{notice_date}}

To,
{{employee_full_name}}
{{employee_job_title}}

Subject: **Employment Termination Notice**

Dear {{employee_full_name}},

This letter serves as formal notice of the termination of your employment with {{employer_company_name}} effective {{termination_effective_date}}. Your employment, which began on {{employment_start_date}}, is being terminated for the following reason: {{termination_reason}}.

Notice Period: {{notice_period}}
Severance/Final Settlement Details: {{severance_details}}
Return of Company Property instructions: {{return_property_instructions}}

If you have any questions, please contact {{contact_person}}.

We thank you for your service and wish you the best in your future endeavors.

Sincerely,
{{authorized_signatory}}
    ''',
        'fields': {
            'employer_company_name': "Employer’s Company Name",
            'employer_address_contact': "Employer’s Address & Contact Info",
            'employee_full_name': "Employee’s Full Name",
            'employee_job_title': "Employee’s Job Title / Position",
            'employment_start_date': "Employment Start Date",
            'termination_effective_date': "Termination Effective Date",
            'termination_reason': "Reason for Termination (e.g., misconduct, redundancy, performance)",
            'notice_period': "Notice Period (if contract requires)",
            'severance_details': "Severance/Final Settlement Details (if applicable)",
            'return_property_instructions': "Return of Company Property instructions",
            'contact_person': "Contact Person for queries (HR/Manager)",
            'notice_date': "Date of Notice",
            'authorized_signatory': "Authorized Signatory (Employer / HR Manager)"
        }
    },
    'legal_demand': {
        'name': 'Legal Demand Notice',
        'description': 'General legal demand notice',
    'template': '''
{{sender_full_name}}
{{sender_address_contact}}

Date: {{notice_date}}

To,
{{recipient_full_name}}
{{recipient_address}}

Subject: **Legal Demand Notice**

Dear {{recipient_full_name}},

This letter serves as a formal demand regarding the following matter:

Description of Transaction/Contract/Obligation: {{transaction_description}}
Amount Due / Relief Demanded: {{amount_due}}
Date on which obligation was due: {{obligation_due_date}}
Breach / Default Details: {{breach_details}}
Timeframe for Compliance: {{compliance_timeframe}}
Consequence of Non-Compliance: {{non_compliance_consequence}}
Supporting Reference: {{supporting_reference}}

Please address this matter promptly to avoid further legal action.

Sincerely,
{{authorized_signature}}
    ''',
        'fields': {
            'sender_full_name': "Sender’s Full Name / Business Name",
            'sender_address_contact': "Sender’s Address & Contact Info",
            'recipient_full_name': "Recipient’s Full Name / Business Name",
            'recipient_address': "Recipient’s Address",
            'transaction_description': "Description of Transaction/Contract/Obligation",
            'amount_due': "Amount Due / Relief Demanded",
            'obligation_due_date': "Date on which obligation was due",
            'breach_details': "Breach / Default Details",
            'compliance_timeframe': "Timeframe for Compliance (e.g., “within 15 days of receipt”)",
            'non_compliance_consequence': "Consequence of Non-Compliance (e.g., legal proceedings)",
            'supporting_reference': "Supporting Reference (invoice/contract/loan agreement)",
            'notice_date': "Date of Notice",
            'authorized_signature': "Signature / Authorized Representative"
        }
    }
}

def get_template_fields(template_type):
    """Get fields for a specific template type"""
    if template_type in LEGAL_TEMPLATES:
        return LEGAL_TEMPLATES[template_type]['fields']
    return {}

def get_template_content(template_type):
    """Get template content for a specific template type"""
    if template_type in LEGAL_TEMPLATES:
        return LEGAL_TEMPLATES[template_type]['template']
    return ""