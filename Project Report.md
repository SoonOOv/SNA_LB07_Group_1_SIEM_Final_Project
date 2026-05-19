<h1 align="center">Final Project Server and Network Administration - LB07 - Group 1 - SIEM</h1>
***
<h1 align="center">Group Member</h1>
<div align="center">
1. Liauw, Jeremy Marvelle - 2702337376<br>
2. Frederick Glenn - 2802479470<br>
3. Agung Adithya Bhaskara - 2702334424<br>
4. Julian Nashwarel Marcello - 2802435121<br>
</div>
***
<h1 align="center">Project Summary</h1>
In this project we will be demonstrating a SIEM program called Wazuh. This project involved deploying and configuring Wazuh environment, both server and agent on two virtual machines to create a simple simulation of a real world SIEM setup, one configured as the Wazuh Server while the other configured as the endpoint with Wazuh Agent while at the same time acting as a mock attacker machine.

The objective of this project is to demonstrate some of Wazuh's capabilities within a safe, legal and controlled environment. This project demonstrated the following capabilities:
- File Integrity Monitoring
  Configured Wazuh to monitor critical directory and file for unauthorized modifications. Alerts were generated in real time whenever the monitored file were modified, showcasing Wazuh capability to detect tampering.
  
- Active Response
  Implemented automated response action to security event, specifically the file integrity monitoring security event. Wazuh triggered the pre-defined response correctly and automatically whenever the security events were generated, demonstrating automated threat mitigation and endpoint protection capabilities that Wazuh has.
  
- Custom Log Integration
  Integrated a custom log into Wazuh by creating custom decoders and rules to parse custom log and generate alerts, proving Wazuh's capabilities to handle non-standard log messages and become a spot for centralized monitoring and analysis.
  
Throughout this project, attack simulations were carried and security events were generated to validate detection accuracy, alert generation and response workflows. This project provided practical experience in managing a SIEM within a virtualized lab environment utilizing Wazuh and VMware.
***
<h1 align="center">Documentation</h1>
### Planning and Setup
We're planning to show Wazuh's basic capabilities or functions as a SIEM by demonstrating an attack against a machine that's monitored by a Wazuh Agent. We'll be demonstrating a few types of attack against this machine and also demonstrate how Wazuh can help blue team with handling these attacks.

We've decided to deploy our project using local VMs to cut cost, furthermore we will be using the pre-built Wazuh OVA (Amazon Linux 2023) file to reduce setup complexity and deployment time allowing us to put more focus on configuring Wazuh to demonstrate its security and monitoring capabilities and as for the agent, we'll be using Ubuntu 22.04.

We'll collaborate on this project utilizing Github so we'll need to create a repository first.
![[IMG_Planning&Setup_1.png]]

We'll also need a way to track task and issues, luckily Github has already provided this for us, so there's nothing more we need to do here.
### Infrastructure Deployment
To deploy the pre-built OVA file we'll just have to import it in to an OVA-compatible virtualization system, we'll be using VMware for this project. To import the OVA file, press ctrl+o, find your Wazuh OVA file and then name your virtual machine and optionally set a custom storage path.

![[IMG_Infrastructure_Deployment_1.png]]

![[IMG_Infrastructure_Deployment_2.png]]

![[IMG_Infrastructure_Deployment_3.png]]

We've successfully imported the VM! Now we need to configure the VM settings, this includes the resources that our VM needs.
![[IMG_Infrastructure_Deployment_4.png]]

> [!NOTE]
Since I'm using VMware with a host that uses AMD processor I encountered a common issue, luckily the [documentation](https://documentation.wazuh.com/current/deployment-options/virtual-machine/virtual-machine.html) also provides a way to fix it.
![[IMG_Infrastructure_Deployment_9.png]]

We'll run our VM now.
![[IMG_Infrastructure_Deployment_5.png]]
We'll login using the provided credentials.
![[IMG_Infrastructure_Deployment_6.png]]

Now, let's try accessing the Wazuh Dashboard

> [!info]
> The default credentials for the Wazuh Dashboard is admin/admin

![[IMG_Infrastructure_Deployment_7.png]]
![[IMG_Infrastructure_Deployment_8.png]]

### Agent Setup
After deploying our Wazuh Server, we will deploy an agent that will monitor another VM and send the logs to the server.

We will use Ubuntu 22.04 for our monitored VM, so let's set it up first. 

1. On VMware click on "Create a New Virtual Machine"
2. Choose the Typical configuration option
3. Select install from Installer disc image file (iso) (Download the [Ubuntu 22.04 iso](https://releases.ubuntu.com/22.04/) file if you haven't already)
4. Click next and fill the fields
5. Click next and pick a name and location for our new VM
6. Configure our disk capacity
7. Configure our VM settings
8. Click finish and launch the VM
   ![[IMG_Agent_Setup_1.png]]
9. Follow the instruction until the VM is done being installed
   ![[IMG_Agent_Setup_2.png]]

Now that we got our VM configured, let's install Wazuh Agent on it! We can follow [this](https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-linux.html)documentation!

1. Go to the Wazuh Dashboard and click on "Deploy New Agent"
2. Fill in the fields
   ![[IMG_Agent_Setup_3.png]]
3. Run the command on the machine that we want to monitor
   ![[IMG_Agent_Setup_4.png]]
4. When we click "Back to agent list", we should see that our Wazuh Agent successfully connected to the Wazuh Server.
   ![[IMG_Agent_Setup_5.png]]

### Detection Engineering

#### File Integrity Monitoring
We can use Wazuh's FIM (File Integrity Monitoring) to monitor specific paths or directories

To tell Wazuh which path or directory to monitor we can use the following syntax
```xml
<syscheck>
   <directories><FILEPATH_OF_MONITORED_FILE></directories>
   <directories><FILEPATH_OF_MONITORED_DIRECTORY></directories>
</syscheck>
```
We will need to append this into the syscheck section on the `/var/ossec/etc/ossec.conf` file and restart our Wazuh Agent to apply the changes

We will demonstrate a scenario
1. Let's say there's an important shell script that will be executed every once in a whille with root permission as a part of a cron job. An attacker finds a way to modify this shell script, practically earning them root privileges. Let's see how Wazuh can help us with this scenario!
	1. Let's configure our Wazuh settings, first the agent's `/var/ossec/etc/ossec.conf` file. Our agent needs to know which file or folder to monitor! So let's add this section into the configuration file inside the `syscheck` element
		```xml
		<frequency>10</frequency>
		<directories realtime="yes" check_all="yes" report_changes="yes">/poc/fim/1/wf</directories>
		```
		This will tell Wazuh Agent to send an a log to the Wazuh Server if there's a change inside the `/poc/fim/1/wf` folder
		
	2. Next, we'll configure our custom detection rules on the server, we can create a new XML file inside the `/var/ossec/etc/rules` folder to add our custom rules. We'll add the following file (Don't forget to make sure the permission and file owner is correct)
	   ```xml
		<group name="syscheck,">
		    <rule id="101000" level="11">
			    <if_sid>550</if_sid>
		        <field name="file">^/poc/fim/1/wf/cron.sh$</field>
		        <description>
			        Critical cron job script $(file) is tampered with.
		        </description>
		    </rule>
		</group>
	   ```
	 This will create a new kind of event or rules, where if our file `/poc/fim/1/wf/cron.sh` is modified Wazuh Server will log an additional event with the specified information.
  
	3. Now let's see if it works! (Remember that we need to restart after adding new configuration) Let's create our `cron.sh` file
	   ![[IMG_DE_FIM_1_1.png]]![[IMG_DE_FIM_1_2.png]]
	4. Let's pretend this script contains something, then we'll simulate an attack by changing this script
	   ![[IMG_DE_FIM_1_3.png|586]]![[IMG_DE_FIM_1_4.png]]![[IMG_DE_FIM_1_5.png]]
	5. It works!
#### Active Response
Besides monitoring Wazuh could also perform a certain action after some certain rules are triggered, this is called an Active Response.

Let's demonstrate this using the previous scenario, when an attacker is able to change a script on our server usually they have access to one of our user account on the server.  For example, the attacker successfully gained a reverse shell to our user account that's hosting our web and they found another vulnerability to chain, escalating their privileges so that they are able to edit that script but stay on the same account. 

Wazuh could help us further by performing an Active Response in the form of disabling the account and kicking the attacker (and everyone) out of the account
1. Let's setup our active response, active response works by executing an executable through a command. Wazuh already has a default executable for disabling account, it's called `disable-account`. So now let's check the command, active response and command is defined on the `/var/ossec/etc/ossec.conf` file on the Wazuh Server. ![[IMG_DE_AR_1_1.png]]
   It's already defined! Now let's check the active response
   ![[IMG_DE_AR_1_2.png]]
   It's not defined yet
   
2. So next, let's define the active response (Don't forget to restart the manager after!)
   ```xml
	<active-response>
	    <disabled>no</disabled>
	    <command>disable-account</command>
	    <location>local</location>
	    <rules_id>101000</rules_id>
	    <timeout>86400</timeout>
	</active-response>
   ```
   This active response will trigger when rule `101000` is triggered (our previous rules that we define), it will then call the `disable-account` which executes the `disable-account` executable, it will be executed locally meaning only on the agent where the rule is triggered (unlike `all` where it will executes on all agent, but in this case since our account only exists locally, the option `local` is the most fitting one), and revert the active response (enabling the account) after a day (86400 seconds) for proper handling by the SOC team. 
   
   But where would `disable-account` get the information on which account to disable? We can get it by using whodata on our FIM configuration like this
   ```xml
   <directories realtime="yes" check_all="yes" report_changes="yes" whodata="yes">/poc/fim/1/wf</directories>
   ```
   But Wazuh's `whodata` relies on Linux's `auditd` program, which we don't currently have. So let's install it, `sudo apt-get install auditd` and `sudo apt-get install audispd-plugins` After installing the plugin don't forget to restart our auditd service and our Wazuh Agent as well. 
   
3. Now let's create an account to test this!
   ![[IMG_DE_AR_1_3.png]]

4. Now we'll pretend that we're an attacker and somehow gained access to the user for the web server, and we also find a way to change our `cron.sh` script.![[IMG_DE_AR_1_4.png]]![[IMG_DE_AR_1_5.png]]
   We can see that now our logs is enriched with data from `auditd` but our active response is still not triggered. After further research, we can see [here](https://github.com/wazuh/wazuh/blob/v4.14.5/src/active-response/active_responses.c) that the default Wazuh active response binary uses `get_username_from_json` function which takes the username from `dstuser` field, while our user is on the `syscheck.audit.user.name` field.
   
5. Well, this won't work. So I'll create a custom program for disabling the user and while we're at it, let's make it so it replaces the `cron.sh` script with a backup! I'll write the script in python for the sake of simplicity. We'll need to give it `750` permission and set its owner to `root:wazuh`. The script is an stateful active response script, this means unlike stateless that can only perform one action, this script would be able to perform a second action after a specific period of time.
   ```python
#!/usr/bin/env python3

import json
import sys
import subprocess
import shutil
import re

LOG_FILE = '/var/ossec/logs/active-responses.log'
SRC_BKP = '/poc/fim/1/bkp/cron.sh.bkp'
DST_BKP = '/poc/fim/1/wf/cron.sh'

def log(msg):
  with open(LOG_FILE, 'a') as f:
    f.write(f'{msg}\n')

def read_input_json():
  try:
    return json.loads(sys.stdin.readline())
  except Exception as e:
    log(f'Error reading input json: {e}')
    sys.exit(1)

def get_command(data):
  command = data.get('command')
  if command is None:
    log(f'Aborted: command field doesn\'exists.')
    sys.exit(0)
  return command

def get_user(data):    
  user = (
    data
    .get('parameters', {})
    .get('alert', {})
    .get('syscheck', {})
    .get('audit', {})
    .get('user', {})
    .get('name')
  )
  if user is None:
    log(f'Aborted: parameters.alert.syscheck.audit.user.name field doesn\'exists.')
    sys.exit(0)
  return user

def valid_user(name):
  return re.match(r'^[a-z_][a-z0-9_-]*[$]?$', name)

def disable_user(name):
  try:
    subprocess.run(
      ['usermod', '-L', name],
      check=True
    )
    subprocess.run(
      ['chage', '-E', '1', name],
      check=True
    )
    subprocess.run(
      ['pkill', '-KILL', '-u', name],
      check=True
    )
    log(f'Disabled user: {name}')
  except Exception as e:
    log(f'Error disabling user \'{name}\': {e}')
    sys.exit(1)

def enable_user(name):
  try:
    subprocess.run(
      ['usermod', '-U', name],
      check=True
    )
    subprocess.run(
      ['chage', '-E', '-1', name],
      check=True
    )
    log(f'Enabled user: {name}')
  except Exception as e:
    log(f'Error enabling user \'{name}\': {e}')
    sys.exit(1)
    
def push_backup():
  try:
    shutil.copy2(SRC_BKP, DST_BKP)
    log(f'Copied {SRC_BKP} --> {DST_BKP}.')
  except Exception as e:
    log(f'Error copying backup script.')
    sys.exit(1)
    
def main():
  log('Start active response rule-101000-response.py')
  protected_user = ['root', 'wazuh']
  json_log = read_input_json()
  command = get_command(json_log)
  user = get_user(json_log)
  log(f'Command: {command}')
  log(f'User: {user}')
  if user in protected_user:
    log('Aborted: Targeted user is a protected user.')
    sys.exit(0)
  elif not valid_user(user):
    log(f'Aborted: User \'{user}\' is invalid.')
    sys.exit(0)
  if command == 'add':
    keys_msg = json.dumps({"version": 1,"origin":{"name": "rule-101000-response-py","module":"active-response"},"command":"check_keys","parameters":{"keys":[json_log.get("rule", {}).get("id")]}})
    print(keys_msg, flush=True)
    json_log2 = read_input_json()
    command2 = get_command(json_log2)
    if command2 != 'continue':
      if command2 == 'abort':
        log('Aborted: Command abort')
        sys.exit(0)
      else:
        log(f'Unknown command: {command}')
    disable_user(user)
    push_backup()
  elif command == 'delete':
    enable_user(user)
  else:
    log(f'Unknown command: {command}')
  log('End active response rule-101000-response.py')
if __name__ == '__main__':
  main()
   ```
   Don't forget we need configure the command, active response and create the backup file `/poc/fim/1/bkp/cron.sh.bkp` as well. I'll put a smaller value for the timeout so we don't have to wait forever to test.
   ```xml
   <command>
	   <name>rule-101000-response-py</name>
	   <executable>rule-101000-response.py</executable>
	   <timeout_allowed>yes</timeout_allowed>
   </command>
   ```
   ```xml
   	<active-response>
	    <disabled>no</disabled>
	    <command>rule-101000-response-py</command>
	    <location>local</location>
	    <rules_id>101000</rules_id>
	    <timeout>30</timeout>
	</active-response>
   ```
   ![[IMG_DE_AR_1_6.png]]
   As always restart the Wazuh Agent and Wazuh Manager to apply our changes
   
6. Now let's test it! The expected result is when `webserver` modifies `cron.sh`, the account would be locked and all current user session would be terminated before the backup file is pushed, since the `cron.sh.bkp` file is configured with `700` permission and it's owned by root, webserver shouldn't be able to access or tamper with the newly pushed backup `cron.sh` and of course after 30 seconds the account would be back up!
   
   Let's use `webserver` to modify `cron.sh`![[IMG_DE_AR_1_7.png]]![[IMG_DE_AR_1_8.png]]
   ![[IMG_DE_AR_1_9.png]]
   As we can see, our active response works properly, the user's session is killed and the account is locked, the backup file is also pushed. Now let's wait 30 seconds and see if the account would be back up!
   ![[IMG_DE_AR_1_10.png]]![[IMG_DE_AR_1_11.png]]
   It's up again! But as we can see, there's 2 alerts even though we only edited it once. That's because when we push the back up, we're applying changes as well as the script (that's ran by root)![[IMG_DE_AR_1_12.png]]
   
7. To prevent this and reduce noises we can override rule 101000 with another rule (just like we override rule 550 with rule 101000), this rule would be triggered when the user field is `root` and it would be level 0 so it doesn't trigger an alert. But that's not the topic of this section, so I won't be demonstrating it
   
#### Custom Log Integration
So far, all of our logs has been integrated by Wazuh by default. So what if we have a custom system that has a custom log or some non-standard applications that has its own logs? We can create custom decoders!

Let's say we have a custom application with a custom logging and monitoring system that use this format
```
MyAPP - 2026-05-19 11:01:22 | page=inventory | level=ERROR | user=bob | action=delete_item | item_id=8764 | result=denied | message=This user doesn't own this item! |
```
By default Wazuh doesn't recognize our format, so we need to configure it first. We can configure it by setting up a custom decoder and put it at the `/var/ossec/etc/decoders` folder on our Wazuh server, we can use the default `local_decoder.xml` file or create our own.

So, let's start
1. We need to create a parent decoder first, this decoder will run `prematch` to classify the logs and to determine if the logs match our custom pattern.
   ```xml
   <decoder name="MyAPPInventory">
	   <prematch>^MyAPP\.*$</prematch>
   </decoder>
   ```
   Then we can restart our Wazuh Manager and run `/var/ossec/bin/wazuh-logtest` to test if our decoder works!![[IMG_CLI_1.png]]
   As we can see the log matches our `MyAPPInventory` decoder that we just made.
   
2. After that we'll create a child decoder, this decoder would be ran if the parent decoder matched something and parse the information from the log for us.
   ```xml
   <decoder name="MyAPPInventory_child">
	   <parent>MyAPPInventory</parent>
	   <regex>^\w+\s-\s(\d\d\d\d-\d\d-\d\d\s\d\d:\d\d:\d\d)\s\|\spage=(\w+)\s\|\slevel=(\w+)\s\|\suser=(\w+)\s\|\saction=(\w+)\s\|\sitem_id=(\d+)\s\|\sresult=(\w+)\s\|\smessage=(\.+)\s\|$</regex>
	   <order>log_time,page,level,user,action,item_id,result,message</order>
   </decoder>
   ```
![[IMG_CLI_2.png]]
As we can see again, now that we have configured our child decoder our data were parsed successfully!

3. Now let's make a rule that would respond to this decoded logs
   ```xml
   <group name="MyAPPInventory,">
	   <rule id="102000" level="5">
		   <decoded_as>MyAPPInventory</decoded_as>
		   <field name="result">denied</field>
		   <description>$(dstuser)'s "$(action)" action were denied because "$(message)"</description>
	   </rule>
   </group>
   ```
   We can test it again using `wazuh-logtest`.![[IMG_CLI_3.png]]
   It works! Our new rule would be called everytime a log is decoded using our `MyAPPInventory` decoder (with the added field condition).
   
4. Now since I don't have this `MyAPP`application (and I won't be making one), we'll just mock the log system, first we have to create a place to store the log file on our client. I'll use `/var/log/MyAPP.log` (Don't forget to set proper permission as well), now we have to tell Wazuh to consider this file as a log, we'll do this by adding this `localfile` section to our `ossec.conf` file on our Wazuh Agent.
   ```xml
   <localfile>
   	   <log_format>syslog</log_format>
	   <location>/var/log/MyAPP.log</location>
   </localfile>
   ```
   
5. Lastly, let's do the mock test and see if it appears on the dashboard![[IMG_CLI_4.png]]![[IMG_CLI_5.png]]![[IMG_CLI_6.png]]
   We can see that our custom log is now integrated with the Wazuh Dashboard as well.
***
<h1 align="center">Contribution Sheet</h1>
<table style="width: 100%;">
<thead>
<tr>
<th style="text-align: center;">Date</th>
<th style="text-align: center;">Contributor</th>
<th style="text-align: center;">Contribution</th>
</tr>
</thead>
<tbody>
<tr>
<th style="text-align: center;">07/05/2026</th>
<th style="text-align: center;">Liauw, Jeremy Marvelle</th>
<th>Project initialization, Planning and Setup, Infrastructure Deployment and Agent Setup</th>
</tr>
<tr>
<th style="text-align: center;">12/05/2026</th>
<th style="text-align: center;">Liauw, Jeremy Marvelle</th>
<th>PoC - File Integrity Monitoring</th>
</tr>
<tr>
<tr>
<th style="text-align: center;">15/05/2026</th>
<th style="text-align: center;">Liauw, Jeremy Marvelle</th>
<th>PoC - Active Response</th>
</tr>
<tr>
<th style="text-align: center;">19/05/2026</th>
<th style="text-align: center;">Liauw, Jeremy Marvelle</th>
<th>Summary and PoC - Custom Log Integration</th>
</tr>
</tbody>
</table>
