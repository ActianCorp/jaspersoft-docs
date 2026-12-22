---
title: "Retrieving Logs"
---

# Retrieving Logs

**To retrieve logs**

1. SSH into your instance using your AWS private key and the user name `ec2-user`.
1. To follow logs, execute this command:

`tail -f /var/log/jasperserver/jasperserver.log`

1. To dump log content, execute this command:

`cat /var/log/jasperserver/jasperserver.log`
