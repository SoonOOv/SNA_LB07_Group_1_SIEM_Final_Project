We will use the pre-built Wazuh OVA to reduce working and presentation time.

The presentation plan is to demo with 3 VMs, 1 for Wazuh, 1 for a Linux Agent and 1 for an attacker machine.

Wazuh
 OS: Amazon Linux 2023
 Wazuh Version: 4.14.5
 VM Config
  CPU (Cores): 4
  RAM: 4 GB
  Storage: 50 GB
Agent Linux
 OS: Ubuntu 22.04
 VM Config:
  CPU (Cores): 1
  RAM: 2 GB
  Storage: 20 GB

## Task List

[X] Planning & Setup - Liauw, Jeremy Marvelle
 [X] Define project scope
 [X] Choose deployment method
 [X] Create GitHub repository
 [X] Set up issue tracking / task board
[X] Infrastructure Deployment - Liauw, Jeremy Marvelle
 [X] Import VM
 [X] Configure VM
 [X] Access Wazuh dashboard
[X] Agent Setup - Liauw, Jeremy Marvelle
 [X] Prepare endpoint machines
 [X] Install Wazuh agents
 [X] Register agents with manager
 [X] Verify connectivity
[ ] Detection Engineering
 [ ] Define detection scenarios (3–5)
 [ ] Map each to expected alerts
 [ ] Execute test activities
 [ ] Validate alerts trigger correctly
[ ] Validation & Stabilization
 [ ] Re-run all test scenarios
 [ ] Fix broken alerts or configs
 [ ] Ensure system stability
 [ ] Take final system snapshot
[ ] Documentation
 [ ] Write installation guide
 [ ] Document architecture
 [ ] Create diagrams (system + data flow)
 [ ] Document detection scenarios
 [ ] Compile screenshots and logs
[ ] Presentation Preparation
 [ ] Create slide deck
 [ ] Write demo script
 [ ] Assign speaking roles
 [ ] Prepare fallback demo (screenshots/video)
[ ] Finalization
 [ ] Perform full demo rehearsal
 [ ] Backup system and files
 [ ] Export all evidence
 [ ] Submit report and materials
## Completion Checklist
[ ] System & Deployment
 [ ] Wazuh dashboard is accessible
 [ ] All core services are running (manager, indexer, dashboard)
 [ ] System runs without crashes or instability
 [ ] VM snapshot or backup exists
[ ] Agents & Data
 [ ] Agents are connected
 [ ] Agents show “active” status
 [ ] Logs are visible in dashboard
 [ ] Different types of logs are present (not empty system)
[ ] Detection Capability
 [ ] Minimum 3 detection scenarios implemented
 [ ] Each scenario reliably triggers an alert
 [ ] Alerts are visible and understandable
 [ ] False positives are reasonably controlled
[ ] Documentation
 [ ] Installation steps clearly documented
 [ ] Architecture diagram included
 [ ] Detection use cases explained
 [ ] Screenshots/log evidence included
[ ] Presentation Readiness
 [ ] Slide deck completed
 [ ] Demo script prepared
 [ ] Each member knows their role
 [ ] Backup demo material prepared
[ ] Deliverables
 [ ] GitHub repository is clean and organized
 [ ] All scripts/configs are included
 [ ] Report is finalized and formatted
 [ ] All required files submitted