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