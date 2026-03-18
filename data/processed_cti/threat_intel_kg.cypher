MERGE (n:TOOL {id:'tool_command_and_scripting_interpreter', label:'Command and Scripting Interpreter', type:'TOOL'});
MERGE (n:TTP {id:'ttp_os_credential_dumping', label:'OS Credential Dumping', type:'TTP'});
MERGE (n:TTP {id:'ttp_lateral_movement', label:'Lateral Movement', type:'TTP'});
MERGE (n:TARGET {id:'target_victims', label:'victims', type:'TARGET'});
MERGE (n:TOOL {id:'tool_network_device_cli', label:'Network Device CLI', type:'TOOL'});
MERGE (n:TOOL {id:'tool_native_api', label:'Native API', type:'TOOL'});
MERGE (n:TTP {id:'ttp_reflective_code_loading', label:'Reflective Code Loading', type:'TTP'});
MERGE (n:TOOL {id:'tool_assembly.load()', label:'Assembly.Load()', type:'TOOL'});
MERGE (n:TOOL {id:'tool_powershell', label:'PowerShell', type:'TOOL'});
MERGE (n:TTP {id:'ttp_process_injection', label:'Process Injection', type:'TTP'});
MERGE (n:MALWARE {id:'malware_malicious_payloads', label:'malicious payloads', type:'MALWARE'});
MERGE (n:VULNERABILITY {id:'vulnerability_vulnerability', label:'Vulnerability', type:'VULNERABILITY'});
MERGE (n:TOOL {id:'tool_access_tokens', label:'access tokens', type:'TOOL'});
MERGE (n:TTP {id:'ttp_token_stealing', label:'token stealing', type:'TTP'});
MERGE (n:TTP {id:'ttp_token_impersonation', label:'token impersonation', type:'TTP'});
MERGE (n:TTP {id:'ttp_create_process_with_token', label:'Create Process with Token', type:'TTP'});
MERGE (n:TOOL {id:'tool_runas_command', label:'runas command', type:'TOOL'});
MERGE (n:TOOL {id:'tool_active_directory_fields', label:'Active Directory fields', type:'TOOL'});
MERGE (n:TARGET {id:'target_windows', label:'Windows', type:'TARGET'});
MERGE (n:TARGET {id:'target_system_level', label:'SYSTEM level', type:'TARGET'});
MERGE (n:TARGET {id:'target_administrator_level', label:'administrator level', type:'TARGET'});
MERGE (n:TTP {id:'ttp_resource_hijacking', label:'Resource Hijacking', type:'TTP'});
MERGE (n:TARGET {id:'target_cloud_environments', label:'cloud environments', type:'TARGET'});
MERGE (n:TOOL {id:'tool_services', label:'services', type:'TOOL'});
MERGE (n:TOOL {id:'tool_daemons', label:'daemons', type:'TOOL'});
MERGE (n:TOOL {id:'tool_agents', label:'agents', type:'TOOL'});
MERGE (n:TOOL {id:'tool_launch_daemon', label:'Launch Daemon', type:'TOOL'});
MERGE (n:TOOL {id:'tool_launch_agent', label:'Launch Agent', type:'TOOL'});
MERGE (n:TARGET {id:'target_linux', label:'Linux', type:'TARGET'});
MERGE (n:TARGET {id:'target_macos', label:'macOS', type:'TARGET'});
MERGE (n:TTP {id:'ttp_exfiltration_over_c2_channel', label:'Exfiltration Over C2 Channel', type:'TTP'});
MERGE (n:MALWARE {id:'malware_obfuscated_files_or_information', label:'Obfuscated Files or Information', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_certutil', label:'certutil', type:'TOOL'});
MERGE (n:TTP {id:'ttp_user_execution', label:'User Execution', type:'TTP'});
MERGE (n:TOOL {id:'tool_windows_copy__b', label:'Windows copy /b', type:'TOOL'});
MERGE (n:TOOL {id:'tool_type_command', label:'type command', type:'TOOL'});
MERGE (n:MALWARE {id:'malware_password_protected_compressed_encrypted_file', label:'password protected compressed/encrypted file', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_operating_systems', label:'operating systems', type:'TOOL'});
MERGE (n:TTP {id:'ttp_phishing', label:'Phishing', type:'TTP'});
MERGE (n:TOOL {id:'tool_dropbox', label:'Dropbox', type:'TOOL'});
MERGE (n:TOOL {id:'tool_onedrive', label:'OneDrive', type:'TOOL'});
MERGE (n:TARGET {id:'target_esxi', label:'ESXi', type:'TARGET'});
MERGE (n:VULNERABILITY {id:'vulnerability_hash_value', label:'hash value', type:'VULNERABILITY'});
MERGE (n:TTP {id:'ttp_phishing_lures', label:'Phishing lures', type:'TTP'});
MERGE (n:VULNERABILITY {id:'vulnerability_file_or_directory_permissions_attributes', label:'file or directory permissions/attributes', type:'VULNERABILITY'});
MERGE (n:MALWARE {id:'malware_malware', label:'malware', type:'MALWARE'});
MERGE (n:MALWARE {id:'malware_ransomware', label:'ransomware', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_artifacts', label:'artifacts', type:'TOOL'});
MERGE (n:THREAT_ACTOR {id:'threat_actor_adversary', label:'adversary', type:'THREAT_ACTOR'});
MERGE (n:TOOL {id:'tool_systeminfo', label:'Systeminfo', type:'TOOL'});
MERGE (n:TTP {id:'ttp_system_information_discovery', label:'System Information Discovery', type:'TTP'});
MERGE (n:TOOL {id:'tool_systemsetup_configuration_tool', label:'Systemsetup configuration tool', type:'TOOL'});
MERGE (n:TOOL {id:'tool_esxcli_utilities', label:'esxcli utilities', type:'TOOL'});
MERGE (n:TOOL {id:'tool_apis', label:'APIs', type:'TOOL'});
MERGE (n:VULNERABILITY {id:'vulnerability_software_vulnerability', label:'software vulnerability', type:'VULNERABILITY'});
MERGE (n:TTP {id:'ttp_exploitation_for_privilege_escalation', label:'Exploitation for Privilege Escalation', type:'TTP'});
MERGE (n:VULNERABILITY {id:'vulnerability_smb', label:'SMB', type:'VULNERABILITY'});
MERGE (n:VULNERABILITY {id:'vulnerability_rdp', label:'RDP', type:'VULNERABILITY'});
MERGE (n:VULNERABILITY {id:'vulnerability_mysql', label:'MySQL', type:'VULNERABILITY'});
MERGE (n:VULNERABILITY {id:'vulnerability_vmware_vcenter', label:'VMware vCenter', type:'VULNERABILITY'});
MERGE (n:TARGET {id:'target_servers', label:'Servers', type:'TARGET'});
MERGE (n:TARGET {id:'target_virtual_machines', label:'virtual machines', type:'TARGET'});
MERGE (n:TTP {id:'ttp_exploit_public_facing_application', label:'Exploit Public-Facing Application', type:'TTP'});
MERGE (n:TOOL {id:'tool_ssh', label:'SSH', type:'TOOL'});
MERGE (n:TOOL {id:'tool_rdp', label:'RDP', type:'TOOL'});
MERGE (n:TTP {id:'ttp_escape_to_host', label:'Escape to Host', type:'TTP'});
MERGE (n:THREAT_ACTOR {id:'threat_actor_lazarus_group', label:'Lazarus Group', type:'THREAT_ACTOR'});
MERGE (n:MALWARE {id:'malware_wannacry', label:'WannaCry', type:'MALWARE'});
MERGE (n:MALWARE {id:'malware_ryuk', label:'Ryuk', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_winrar', label:'WinRAR', type:'TOOL'});
MERGE (n:VULNERABILITY {id:'vulnerability_cve_2017_0199', label:'CVE-2017-0199', type:'VULNERABILITY'});
MERGE (n:TTP {id:'ttp_spear_phishing', label:'Spear phishing', type:'TTP'});
MERGE (n:TOOL {id:'tool_bonjour_application', label:'Bonjour application', type:'TOOL'});
MERGE (n:TOOL {id:'tool_bonjour_mdnsresponder_daemon', label:'Bonjour mDNSResponder daemon', type:'TOOL'});
MERGE (n:TOOL {id:'tool_mdns_query', label:'mDNS query', type:'TOOL'});
MERGE (n:TARGET {id:'target_macos_hosts', label:'macOS hosts', type:'TARGET'});
MERGE (n:VULNERABILITY {id:'vulnerability_vulnerable_services', label:'vulnerable services', type:'VULNERABILITY'});
MERGE (n:VULNERABILITY {id:'vulnerability_secret_keys', label:'secret keys', type:'VULNERABILITY'});
MERGE (n:MALWARE {id:'malware_malware_samples_configuration_files', label:'malware samples/configuration files', type:'MALWARE'});
MERGE (n:VULNERABILITY {id:'vulnerability_software_vulnerabilities', label:'software vulnerabilities', type:'VULNERABILITY'});
MERGE (n:TARGET {id:'target_web_browsers', label:'Web browsers', type:'TARGET'});
MERGE (n:TTP {id:'ttp_spearphishing_link', label:'Spearphishing Link', type:'TTP'});
MERGE (n:TOOL {id:'tool_vnc', label:'VNC', type:'TOOL'});
MERGE (n:TOOL {id:'tool_tor_hidden_service', label:'Tor hidden service', type:'TOOL'});
MERGE (n:TOOL {id:'tool_shadowlink', label:'ShadowLink', type:'TOOL'});
MERGE (n:TARGET {id:'target_valid_accounts', label:'Valid Accounts', type:'TARGET'});
MERGE (n:MALWARE {id:'malware_arbitrary_code', label:'arbitrary code', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_removable_media', label:'removable media', type:'TOOL'});
MERGE (n:TARGET {id:'target_pcs', label:'PCs', type:'TARGET'});
MERGE (n:THREAT_ACTOR {id:'threat_actor_valid_accounts', label:'Valid Accounts', type:'THREAT_ACTOR'});
MERGE (n:TOOL {id:'tool_apple_remote_desktop', label:'Apple Remote Desktop', type:'TOOL'});
MERGE (n:VULNERABILITY {id:'vulnerability_transparency,_consent,_and_control', label:'Transparency, Consent, and Control', type:'VULNERABILITY'});
MERGE (n:TTP {id:'ttp_remote_code_execution', label:'Remote Code Execution', type:'TTP'});
MERGE (n:TTP {id:'ttp_defacement', label:'Defacement', type:'TTP'});
MERGE (n:THREAT_ACTOR {id:'threat_actor_apt29', label:'APT29', type:'THREAT_ACTOR'});
MERGE (n:TOOL {id:'tool_mimikatz', label:'Mimikatz', type:'TOOL'});
MERGE (n:TTP {id:'ttp_solarwinds_supply_chain_attack', label:'SolarWinds supply chain attack', type:'TTP'});
MERGE (n:MALWARE {id:'malware_insecurely_stored_credentials', label:'insecurely stored credentials', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_shared_modules', label:'shared modules', type:'TOOL'});
MERGE (n:TOOL {id:'tool_dlfcn.h', label:'dlfcn.h', type:'TOOL'});
MERGE (n:TOOL {id:'tool_dlopen', label:'dlopen', type:'TOOL'});
MERGE (n:TOOL {id:'tool_loadlibrary', label:'LoadLibrary', type:'TOOL'});
MERGE (n:TOOL {id:'tool_javascript', label:'JavaScript', type:'TOOL'});
MERGE (n:MALWARE {id:'malware_initial_access_payloads', label:'Initial Access payloads', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_container_management_socket', label:'container management socket', type:'TOOL'});
MERGE (n:TOOL {id:'tool_docker.sock', label:'docker.sock', type:'TOOL'});
MERGE (n:TTP {id:'ttp_container_administration_command', label:'Container Administration Command', type:'TTP'});
MERGE (n:VULNERABILITY {id:'vulnerability_global_symbolic_links', label:'global symbolic links', type:'VULNERABILITY'});
MERGE (n:TARGET {id:'target_virtual_machine', label:'virtual machine', type:'TARGET'});
MERGE (n:TARGET {id:'target_hypervisor', label:'hypervisor', type:'TARGET'});
MERGE (n:TOOL {id:'tool_bind_parameter', label:'bind parameter', type:'TOOL'});
MERGE (n:TOOL {id:'tool_cron', label:'cron', type:'TOOL'});
MERGE (n:TOOL {id:'tool_unshare', label:'unshare', type:'TOOL'});
MERGE (n:TOOL {id:'tool_keyctl', label:'keyctl', type:'TOOL'});
MERGE (n:TOOL {id:'tool_privileged_container', label:'privileged container', type:'TOOL'});
MERGE (n:TTP {id:'ttp_social_engineering', label:'social engineering', type:'TTP'});
MERGE (n:MALWARE {id:'malware_malicious_code', label:'malicious code', type:'MALWARE'});
MERGE (n:TARGET {id:'target_computer', label:'computer', type:'TARGET'});
MERGE (n:MALWARE {id:'malware_credentials', label:'credentials', type:'MALWARE'});
MERGE (n:TTP {id:'ttp_initial_access', label:'Initial Access', type:'TTP'});
MERGE (n:TTP {id:'ttp_obfuscated_files_or_information', label:'Obfuscated Files or Information', type:'TTP'});
MERGE (n:MALWARE {id:'malware_encoded', label:'encoded', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_password_protected_compressed_encrypted_file', label:'password protected compressed/encrypted file', type:'TOOL'});
MERGE (n:TOOL {id:'tool_environment_variables', label:'environment variables', type:'TOOL'});
MERGE (n:TOOL {id:'tool_aliases', label:'aliases', type:'TOOL'});
MERGE (n:TOOL {id:'tool_characters', label:'characters', type:'TOOL'});
MERGE (n:TOOL {id:'tool_platform_language_specific_semantics', label:'platform/language specific semantics', type:'TOOL'});
MERGE (n:TTP {id:'ttp_brute_force', label:'brute force', type:'TTP'});
MERGE (n:TOOL {id:'tool_oauth', label:'OAuth', type:'TOOL'});
MERGE (n:TOOL {id:'tool_oauth_2.0', label:'OAuth 2.0', type:'TOOL'});
MERGE (n:MALWARE {id:'malware_application_refresh_tokens', label:'Application refresh tokens', type:'MALWARE'});
MERGE (n:MALWARE {id:'malware_oauth_access_token', label:'OAuth access token', type:'MALWARE'});
MERGE (n:TOOL {id:'tool_microsoft_identity_platform', label:'Microsoft Identity Platform', type:'TOOL'});
MERGE (n:TTP {id:'ttp_system_network_configuration_discovery', label:'System Network Configuration Discovery', type:'TTP'});
MERGE (n:TOOL {id:'tool_task_scheduling', label:'task scheduling', type:'TOOL'});
MERGE (n:TARGET {id:'target_windows_environments', label:'Windows environments', type:'TARGET'});
MERGE (n:TTP {id:'ttp_task_scheduling', label:'task scheduling', type:'TTP'});
MERGE (n:TTP {id:'ttp_system_binary_proxy_execution', label:'System Binary Proxy Execution', type:'TTP'});
MERGE (n:TOOL {id:'tool_microsoft_signed_files', label:'Microsoft-signed files', type:'TOOL'});
MERGE (n:TOOL {id:'tool_split', label:'split', type:'TOOL'});
MERGE (n:TARGET {id:'target_windows_systems', label:'Windows systems', type:'TARGET'});
MERGE (n:TTP {id:'ttp_tech_support_scams', label:'tech support scams', type:'TTP'});
MERGE (n:TTP {id:'ttp_vishing', label:'vishing', type:'TTP'});
MERGE (n:TTP {id:'ttp_account_manipulation', label:'account manipulation', type:'TTP'});
MERGE (n:TOOL {id:'tool_wmi', label:'WMI', type:'TOOL'});
MERGE (n:TTP {id:'ttp_inhibit_system_recovery', label:'Inhibit System Recovery', type:'TTP'});
MERGE (n:TARGET {id:'target_remote_services', label:'Remote Services', type:'TARGET'});
MERGE (n:TARGET {id:'target_distributed_component_object_model', label:'Distributed Component Object Model', type:'TARGET'});
MERGE (n:TOOL {id:'tool_alternate_authentication_material', label:'Alternate Authentication Material', type:'TOOL'});
MERGE (n:TOOL {id:'tool_microsoft_active_directory_(ad)', label:'Microsoft Active Directory (AD)', type:'TOOL'});
MERGE (n:TTP {id:'ttp_domain_or_tenant_policy_modification', label:'domain or tenant policy modification', type:'TTP'});

MATCH (a {id:'tool_command_and_scripting_interpreter'}), (b {id:'tool_environment_variables'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_command_and_scripting_interpreter'}), (b {id:'tool_aliases'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_command_and_scripting_interpreter'}), (b {id:'tool_characters'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_command_and_scripting_interpreter'}), (b {id:'tool_platform_language_specific_semantics'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_os_credential_dumping'}), (b {id:'ttp_lateral_movement'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_lateral_movement'}), (b {id:'ttp_remote_code_execution'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'target_victims'}), (b {id:'target_computer'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_network_device_cli'}), (b {id:'ttp_system_information_discovery'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_native_api'}), (b {id:'tool_dlfcn.h'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_reflective_code_loading'}), (b {id:'tool_assembly.load()'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_reflective_code_loading'}), (b {id:'vulnerability_vulnerability'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'tool_assembly.load()'}), (b {id:'malware_malicious_payloads'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_powershell'}), (b {id:'tool_assembly.load()'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_powershell'}), (b {id:'vulnerability_hash_value'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_powershell'}), (b {id:'ttp_inhibit_system_recovery'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_powershell'}), (b {id:'target_valid_accounts'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_process_injection'}), (b {id:'malware_arbitrary_code'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_access_tokens'}), (b {id:'target_windows'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'tool_access_tokens'}), (b {id:'ttp_token_impersonation'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_access_tokens'}), (b {id:'ttp_create_process_with_token'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_access_tokens'}), (b {id:'tool_runas_command'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_access_tokens'}), (b {id:'tool_active_directory_fields'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_token_stealing'}), (b {id:'ttp_token_impersonation'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_token_stealing'}), (b {id:'ttp_create_process_with_token'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_token_impersonation'}), (b {id:'target_system_level'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_create_process_with_token'}), (b {id:'target_system_level'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_runas_command'}), (b {id:'target_administrator_level'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_active_directory_fields'}), (b {id:'target_administrator_level'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_services'}), (b {id:'malware_malicious_payloads'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_services'}), (b {id:'target_windows'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_services'}), (b {id:'target_linux'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_daemons'}), (b {id:'malware_malicious_payloads'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_daemons'}), (b {id:'target_windows'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_daemons'}), (b {id:'target_linux'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_agents'}), (b {id:'malware_malicious_payloads'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_agents'}), (b {id:'target_windows'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_agents'}), (b {id:'target_linux'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_launch_daemon'}), (b {id:'malware_malicious_payloads'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_launch_daemon'}), (b {id:'target_macos'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_launch_agent'}), (b {id:'malware_malicious_payloads'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_launch_agent'}), (b {id:'target_macos'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'target_macos'}), (b {id:'vulnerability_transparency,_consent,_and_control'})
MERGE (a)-[:VULNERABLE_TO]->(b);
MATCH (a {id:'ttp_exfiltration_over_c2_channel'}), (b {id:'malware_encoded'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_obfuscated_files_or_information'}), (b {id:'tool_certutil'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'malware_obfuscated_files_or_information'}), (b {id:'tool_windows_copy__b'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'malware_obfuscated_files_or_information'}), (b {id:'tool_type_command'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'malware_obfuscated_files_or_information'}), (b {id:'malware_password_protected_compressed_encrypted_file'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_certutil'}), (b {id:'malware_obfuscated_files_or_information'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_certutil'}), (b {id:'vulnerability_hash_value'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_user_execution'}), (b {id:'malware_malware'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_user_execution'}), (b {id:'ttp_phishing'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_windows_copy__b'}), (b {id:'malware_obfuscated_files_or_information'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_type_command'}), (b {id:'malware_obfuscated_files_or_information'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_password_protected_compressed_encrypted_file'}), (b {id:'malware_obfuscated_files_or_information'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_phishing'}), (b {id:'malware_malicious_code'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_phishing'}), (b {id:'ttp_social_engineering'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_phishing'}), (b {id:'target_victims'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_dropbox'}), (b {id:'vulnerability_hash_value'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_onedrive'}), (b {id:'vulnerability_hash_value'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_phishing_lures'}), (b {id:'tool_dropbox'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_phishing_lures'}), (b {id:'tool_onedrive'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'malware_malware'}), (b {id:'malware_ransomware'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_malware'}), (b {id:'malware_malicious_code'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_ransomware'}), (b {id:'target_virtual_machines'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_ransomware'}), (b {id:'target_cloud_environments'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_ransomware'}), (b {id:'vulnerability_vulnerability'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'threat_actor_adversary'}), (b {id:'tool_systeminfo'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_adversary'}), (b {id:'tool_systemsetup_configuration_tool'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_adversary'}), (b {id:'tool_network_device_cli'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_adversary'}), (b {id:'tool_esxcli_utilities'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_adversary'}), (b {id:'tool_apis'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_adversary'}), (b {id:'ttp_user_execution'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_adversary'}), (b {id:'ttp_tech_support_scams'})
MERGE (a)-[:ATTRIBUTED_TO]->(b);
MATCH (a {id:'tool_systeminfo'}), (b {id:'ttp_system_information_discovery'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_systemsetup_configuration_tool'}), (b {id:'ttp_system_information_discovery'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_esxcli_utilities'}), (b {id:'ttp_system_information_discovery'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_apis'}), (b {id:'ttp_system_information_discovery'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'vulnerability_software_vulnerability'}), (b {id:'vulnerability_smb'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'vulnerability_software_vulnerability'}), (b {id:'vulnerability_rdp'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'vulnerability_software_vulnerability'}), (b {id:'vulnerability_mysql'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'vulnerability_software_vulnerability'}), (b {id:'vulnerability_vmware_vcenter'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'ttp_exploitation_for_privilege_escalation'}), (b {id:'vulnerability_global_symbolic_links'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_exploitation_for_privilege_escalation'}), (b {id:'target_esxi'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_exploitation_for_privilege_escalation'}), (b {id:'target_virtual_machine'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_exploitation_for_privilege_escalation'}), (b {id:'target_hypervisor'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_exploitation_for_privilege_escalation'}), (b {id:'ttp_lateral_movement'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'vulnerability_smb'}), (b {id:'target_servers'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'vulnerability_vmware_vcenter'}), (b {id:'target_virtual_machines'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'ttp_exploit_public_facing_application'}), (b {id:'ttp_escape_to_host'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'threat_actor_lazarus_group'}), (b {id:'malware_wannacry'})
MERGE (a)-[:ATTRIBUTED_TO]->(b);
MATCH (a {id:'threat_actor_lazarus_group'}), (b {id:'malware_ryuk'})
MERGE (a)-[:ATTRIBUTED_TO]->(b);
MATCH (a {id:'threat_actor_lazarus_group'}), (b {id:'tool_winrar'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_lazarus_group'}), (b {id:'ttp_spear_phishing'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'malware_wannacry'}), (b {id:'vulnerability_cve_2017_0199'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'malware_ryuk'}), (b {id:'vulnerability_cve_2017_0199'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'tool_winrar'}), (b {id:'malware_wannacry'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_winrar'}), (b {id:'malware_ryuk'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_bonjour_application'}), (b {id:'target_macos_hosts'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_bonjour_application'}), (b {id:'vulnerability_vulnerable_services'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_bonjour_mdnsresponder_daemon'}), (b {id:'target_macos_hosts'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_bonjour_mdnsresponder_daemon'}), (b {id:'vulnerability_vulnerable_services'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_mdns_query'}), (b {id:'target_macos_hosts'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_mdns_query'}), (b {id:'vulnerability_vulnerable_services'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_malware_samples_configuration_files'}), (b {id:'vulnerability_secret_keys'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_spearphishing_link'}), (b {id:'target_web_browsers'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_spearphishing_link'}), (b {id:'malware_oauth_access_token'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_shadowlink'}), (b {id:'tool_tor_hidden_service'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_shadowlink'}), (b {id:'tool_tor_hidden_service'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_shadowlink'}), (b {id:'tool_rdp'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_shadowlink'}), (b {id:'tool_rdp'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_removable_media'}), (b {id:'target_pcs'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'threat_actor_valid_accounts'}), (b {id:'tool_ssh'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_valid_accounts'}), (b {id:'tool_vnc'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_valid_accounts'}), (b {id:'target_macos'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'threat_actor_valid_accounts'}), (b {id:'target_servers'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_apple_remote_desktop'}), (b {id:'tool_vnc'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_apple_remote_desktop'}), (b {id:'tool_vnc'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_apple_remote_desktop'}), (b {id:'tool_ssh'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_apple_remote_desktop'}), (b {id:'tool_ssh'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'vulnerability_transparency,_consent,_and_control'}), (b {id:'target_macos'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'ttp_remote_code_execution'}), (b {id:'vulnerability_transparency,_consent,_and_control'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_apt29'}), (b {id:'tool_mimikatz'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'threat_actor_apt29'}), (b {id:'ttp_solarwinds_supply_chain_attack'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'tool_shared_modules'}), (b {id:'tool_native_api'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_dlfcn.h'}), (b {id:'tool_dlopen'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_loadlibrary'}), (b {id:'target_linux'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_loadlibrary'}), (b {id:'target_macos'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_loadlibrary'}), (b {id:'target_windows'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_javascript'}), (b {id:'malware_encoded'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_container_administration_command'}), (b {id:'target_esxi'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_container_administration_command'}), (b {id:'target_virtual_machine'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'vulnerability_global_symbolic_links'}), (b {id:'target_esxi'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'vulnerability_global_symbolic_links'}), (b {id:'target_virtual_machine'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'vulnerability_global_symbolic_links'}), (b {id:'target_hypervisor'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'tool_bind_parameter'}), (b {id:'tool_container_management_socket'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_bind_parameter'}), (b {id:'tool_docker.sock'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_cron'}), (b {id:'tool_container_management_socket'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_cron'}), (b {id:'tool_docker.sock'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_unshare'}), (b {id:'tool_container_management_socket'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_unshare'}), (b {id:'tool_docker.sock'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_keyctl'}), (b {id:'tool_container_management_socket'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_keyctl'}), (b {id:'tool_docker.sock'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_privileged_container'}), (b {id:'tool_container_management_socket'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_privileged_container'}), (b {id:'tool_docker.sock'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'malware_malicious_code'}), (b {id:'target_computer'})
MERGE (a)-[:EXPLOITS]->(b);
MATCH (a {id:'malware_credentials'}), (b {id:'ttp_initial_access'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'malware_encoded'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'tool_password_protected_compressed_encrypted_file'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'tool_javascript'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'tool_command_and_scripting_interpreter'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'tool_environment_variables'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'tool_aliases'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'tool_characters'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'tool_platform_language_specific_semantics'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'ttp_initial_access'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_obfuscated_files_or_information'}), (b {id:'ttp_user_execution'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_password_protected_compressed_encrypted_file'}), (b {id:'malware_encoded'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'ttp_brute_force'}), (b {id:'target_valid_accounts'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_oauth'}), (b {id:'malware_oauth_access_token'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_oauth_2.0'}), (b {id:'malware_oauth_access_token'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'malware_application_refresh_tokens'}), (b {id:'malware_oauth_access_token'})
MERGE (a)-[:DELIVERS]->(b);
MATCH (a {id:'tool_microsoft_identity_platform'}), (b {id:'tool_oauth'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_microsoft_identity_platform'}), (b {id:'tool_oauth_2.0'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_task_scheduling'}), (b {id:'malware_malicious_code'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_task_scheduling'}), (b {id:'target_windows_environments'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_system_binary_proxy_execution'}), (b {id:'tool_microsoft_signed_files'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_system_binary_proxy_execution'}), (b {id:'tool_split'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'tool_microsoft_signed_files'}), (b {id:'target_windows_systems'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'target_windows_systems'}), (b {id:'target_remote_services'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_tech_support_scams'}), (b {id:'ttp_vishing'})
MERGE (a)-[:USES]->(b);
MATCH (a {id:'ttp_account_manipulation'}), (b {id:'target_valid_accounts'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'tool_wmi'}), (b {id:'target_windows_systems'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'target_remote_services'}), (b {id:'target_distributed_component_object_model'})
MERGE (a)-[:TARGETS]->(b);
MATCH (a {id:'ttp_domain_or_tenant_policy_modification'}), (b {id:'tool_microsoft_active_directory_(ad)'})
MERGE (a)-[:USES]->(b);
