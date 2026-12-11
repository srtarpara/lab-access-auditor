# Security Control Register

## AC-001 — Employee Offboarding Review

### Control Objective

To reduce the risk of unauthorized access to laboratory information systems by identifying active user accounts associated with employees whose employment has ended.

### Risk Description

Failure to revoke access following employee termination may result in unauthorized access to laboratory information systems. This could lead to the exposure of sensitive information, unauthorized modification or deletion of laboratory records, and disruption of laboratory systems and operations.

### Control Type

This control is classified as an automated detective control because it identifies existing access policy violations rather than preventing them from occurrring. Although the detection process is automated, the review and remediation of identified violations require intervention by authorized personnel.

### Policy Requirement

All user accounts associated with departed employees must be deactivated no later than the end of their final day of employment. A policy violation occurs when a user account remains active beyond the associated employee's employment end date.

### Testing Methodology

The audit is performed by comparing employee employment records against user account records using a unique employee identifier. Employees whose employment end dates precede the audit data are identified and stored in a dictionary alongside their corresponding end dates.

User account records are then evaluated against the dictionary to identify active accounts associated with departed employees. Identified policy violations are documented in an audit report and flagged for manual review by authorized personnel.

### Audit Evidence

For each identified policy violation, the auditor generates a structured finding containing the finding type, employee ID, username, employment end date, and account status. The audit report also includes a recommended action requiring manual review.

This information provides authorized personnel with the evidence necessary to investigate identified policy violations and determine appropriate remediation.

### Test Results

The auditor was evaluated using a synthetic dataset consisting of 120 employee records and 140 user account records. The dataset contained 17 expected policy violations, all of which were successfully identified by the auditor.

Automated unit testing was conducted to validate the accuracy and reliability of the auditor's detection logic.

Test #1 — Departed Employee Identification

Verified that employees were correctly classified as departed based on their employment end dates relative to the audit date.

Test #2 — Active Account Violation Detection

Verified that multiple active accounts associated with a departed employee were correctly flagged as policy violations.

Test #3 — No Departed Employees

Verified that no policy violations were reported when no departed employees were identified.

Test #4 — Inactive Accounts

Verified that no policy violations were reported for a departed employee whose account was inactive.

All four automated unit tests passed, demonstrating that the auditor's detection logic operated as expected within the tested scenarios.

### Recommended Remediation

Upon identification of a policy violation, authorized IT or security personnel should review the associated employment and user account records to validate the finding.

If the violation is confirmed, an authorized system administrator should promptly deactivate the account in accordance with established access management procedures.

A follow-up audit should be conducted using updated user account records to verify that the violation has been resolved. Remediation activities and verification results should be documented for accountability and future audit reviews.

### Control Limitations

The effectiveness of this control is dependent on the accuracy, completeness, and timeliness of the supplied employee and user account records.

Outdated employee records may cause the auditor to overlook active accounts associated with departed employees, resulting in false negatives. Inaccurate employee or user account records may also result in false positives. Additionally, the auditor has limited input validation and assumes that the supplied CSV files contain properly formatted data.

The auditor operates as a read-only tool and cannot independently deactivate user accounts or remediate identified policy violations. Its current scope is limited to employee offboarding violations and does not evaluate role-based permissions, orphaned accounts, or other access control violations.

The auditor has been developed and tested exclusively using synthetic data and does not interact with live healthcare information systems. Therefore, its effectiveness in a real-world healthcare environment has not been established.

The current audit report does not explicitly include the audit date, which limits the traceability and reproducibility of reported findings.