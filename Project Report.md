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
Summary
***
<h1 align="center">Documentation</h1>
### Planning and Setup
We're planning to show Wazuh's basic capabilities or functions as a SIEM by demonstrating an attack against a machine that's monitored by a Wazuh Agent. We'll be demonstrating a few types of attack against this machine and also demonstrate how Wazuh can help blue team with handling these attacks.

We've decided to deploy our project using local VMs to cut cost, furthermore we will be using the pre-built Wazuh OVA (Amazon Linux 2023) file to reduce working time and presentation time in the future and as for the agent, we'll be using Ubuntu 22.04.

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
<th style="text-align: center;">a</th>
<th style="text-align: center;">b</th>
<th>c</th>
</tr>
</tbody>
</table>
