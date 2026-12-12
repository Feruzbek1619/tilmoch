# Security Policy

Tilmoch ships Markdown skills, a CSV glossary and small dependency-free Python scripts. The main risk is a malicious change to a script or a skill that tells an agent to do something unsafe.

- Scripts must stay dependency-free and must not touch the network or files outside their arguments.
- Skills must not instruct an agent to run downloaded code, send data anywhere, or change system settings.

To report a problem privately, use **Security -> Report a vulnerability** on GitHub. Please do not open a public issue for security reports.
