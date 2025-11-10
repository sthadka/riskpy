
Top 20 Riskiest Deployments:

1. Deployment: machine-config-daemon
  ID: b473d948-91da-41f3-9385-ebae032e6e33
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 11.25

  Risk Breakdown:

    * Policy Violations:
         Score: 2.50
         Max Weight: 4.00
         Contributing Factors:
           - Fixable Critical Severity in non-`rhacs-` namespaces on Prod (severity: High)
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - Red Hat Package Manager Execution (severity: Low)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1374928589" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1472352453" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2364703703" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-262853486" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4267653666" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-361770206" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1062008582" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1709556131" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4056920399" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1348507605" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2184829233" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-94564062" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2017609287" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-414285835" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-715661637" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-537240527" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3630609543" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:6a962ad9b7608d63e6eae9caf5a289cb09c06828d81bb610368d7b137860a740" contains 13 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:28a5aeb02ec9a11295610d314aa70f441d51d9326d3e9840843375dd5292305a" contains 23 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


2. Deployment: machine-config-daemon
  ID: ea7f2509-1353-4c43-ba31-ea72b04b24c5
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 11.25

  Risk Breakdown:

    * Policy Violations:
         Score: 2.50
         Max Weight: 4.00
         Contributing Factors:
           - Fixable Critical Severity in non-`rhacs-` namespaces on Prod (severity: High)
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - Red Hat Package Manager Execution (severity: Low)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2700740429" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-529761047" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1428143827" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-357570394" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2271154232" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-102960766" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1476196154" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3951593579" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1297522490" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-708440351" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-45594810" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1697932516" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:6a962ad9b7608d63e6eae9caf5a289cb09c06828d81bb610368d7b137860a740" contains 13 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:28a5aeb02ec9a11295610d314aa70f441d51d9326d3e9840843375dd5292305a" contains 23 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


3. Deployment: ovnkube-node
  ID: e64adb47-e79a-4ead-b78c-85946da2f2aa
  Namespace: openshift-ovn-kubernetes
  Cluster: 
  Risk Score: 9.02

  Risk Breakdown:

    * Policy Violations:
         Score: 2.32
         Max Weight: 4.00
         Contributing Factors:
           - Fixable Critical Severity in non-`rhacs-` namespaces on Prod (severity: High)
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 3.46
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "cat" with args "--coreutils-prog-shebang=cat /usr/bin/cat /var/run/ovn/ovnnb_db.pid" in container northd
           - Detected execution of suspicious process "sed" with args "s,/ovn/scripts,," in container northd
           - Detected execution of suspicious process "awk" with args "NR==1{print $NF}" in container northd
           - Detected execution of suspicious process "ovn-ctl" with args "/usr/share/ovn/scripts/ovn-ctl stop_northd" in container northd
           - Detected execution of suspicious process "sed" with args "s,/[^/]*$,," in container northd

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:6a962ad9b7608d63e6eae9caf5a289cb09c06828d81bb610368d7b137860a740" contains 23 CVEs with severities ranging between Low and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:6a962ad9b7608d63e6eae9caf5a289cb09c06828d81bb610368d7b137860a740" contains 23 CVEs with severities ranging between Low and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:64c040792f7bdbeec13400e1bab731599b5e03b81afef31b08d189eb676c7508" contains 17 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:64c040792f7bdbeec13400e1bab731599b5e03b81afef31b08d189eb676c7508" contains 17 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:64c040792f7bdbeec13400e1bab731599b5e03b81afef31b08d189eb676c7508" contains 17 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:64c040792f7bdbeec13400e1bab731599b5e03b81afef31b08d189eb676c7508" contains 17 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:64c040792f7bdbeec13400e1bab731599b5e03b81afef31b08d189eb676c7508" contains 17 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:64c040792f7bdbeec13400e1bab731599b5e03b81afef31b08d189eb676c7508" contains 17 CVEs with severities ranging between Moderate and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


4. Deployment: machine-config-daemon
  ID: d3142e0e-b472-4da3-93e5-4c41c76272a5
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.55

  Risk Breakdown:

    * Policy Violations:
         Score: 1.90
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-743dcf46-d349-4eb3-9ce5-de81dc219d27 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 264a81f5720d4121191b7675a474df9600628b2d36f51f89e434d29f493b8d96:/ /run/mco-extensions/os-extensions-content-761669233" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-6e4efeac-30ae-4cf8-8dc8-4f8c83a93cd8" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-ec74942e-9507-4069-b138-7a39eda1e3f8" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-761669233" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-743dcf46-d349-4eb3-9ce5-de81dc219d27" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-743dcf46-d349-4eb3-9ce5-de81dc219d27" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 874bce595d7496cb21ea2dc9dd37912691db03e6417317206dff28c8c164fb2c:/ /run/mco-extensions/os-extensions-content-1794735781" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e49b9a4f8c49af8d521b7642ea90069aaac14424ded55bb688c567463c9b1698:/ /run/mco-extensions/os-extensions-content-2080270589" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e49b9a4f8c49af8d521b7642ea90069aaac14424ded55bb688c567463c9b1698:/ /run/mco-extensions/os-extensions-content-2080270589" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2080270589" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e49b9a4f8c49af8d521b7642ea90069aaac14424ded55bb688c567463c9b1698:/ /run/mco-extensions/os-extensions-content-2080270589" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-f0444110-027c-41f6-80ee-5858363d7c21" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-309d3e2e-36de-44ec-92eb-35dfd63c4459" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-f0444110-027c-41f6-80ee-5858363d7c21" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-f0444110-027c-41f6-80ee-5858363d7c21 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-ba883cc1-fd1c-4cdc-9735-072f6cf62bb1" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-6964299f-3587-4805-876f-fa0c3a71d5bf quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 730bc932a5d43126052d85ac5b274b34bdbbfa37e8a04a3b81cc30d1ea08f784:/ /run/mco-extensions/os-extensions-content-1351716712" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp dedcae22b6f2ea6142df4755c0437e762af67ba395ee55aed05dd69fe1775c5b:/ /run/mco-extensions/os-extensions-content-2637478296" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp dedcae22b6f2ea6142df4755c0437e762af67ba395ee55aed05dd69fe1775c5b:/ /run/mco-extensions/os-extensions-content-2637478296" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-e7e063c2-ca24-489c-a663-15d92c402360 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp dedcae22b6f2ea6142df4755c0437e762af67ba395ee55aed05dd69fe1775c5b:/ /run/mco-extensions/os-extensions-content-2637478296" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-e7e063c2-ca24-489c-a663-15d92c402360" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-e7e063c2-ca24-489c-a663-15d92c402360" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2637478296" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1793250556" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1264693457" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-2e886eb0-420f-4563-95d5-1a4e050ba786 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-79fbb659-1a22-4316-bf92-5647d9315892" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 96484b4fda5f43811c5d201a4e459cfd9599fb105963e9c5e120645d60020526:/ /run/mco-extensions/os-extensions-content-1924011211" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 96484b4fda5f43811c5d201a4e459cfd9599fb105963e9c5e120645d60020526:/ /run/mco-extensions/os-extensions-content-1924011211" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e3e1c571c0b3111c324650b584c5430af365225a6f96222523d674087ec9523e:/ /run/mco-extensions/os-extensions-content-3347489105" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e3e1c571c0b3111c324650b584c5430af365225a6f96222523d674087ec9523e:/ /run/mco-extensions/os-extensions-content-3347489105" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 96484b4fda5f43811c5d201a4e459cfd9599fb105963e9c5e120645d60020526:/ /run/mco-extensions/os-extensions-content-1924011211" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e3e1c571c0b3111c324650b584c5430af365225a6f96222523d674087ec9523e:/ /run/mco-extensions/os-extensions-content-3347489105" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-2691519b-1e1e-438f-b78f-9095a9845668" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-3b1f12fa-bd52-4fd3-a5d9-941967abd579" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp bf5d76bc2f198236e5363181be5f781afbb2e11eb14b733379fca2aeaa91c024:/ /run/mco-extensions/os-extensions-content-2995771807" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-e631a95e-3ecf-4c0c-8bd7-920d7c7e308c quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-6964299f-3587-4805-876f-fa0c3a71d5bf" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp bf5d76bc2f198236e5363181be5f781afbb2e11eb14b733379fca2aeaa91c024:/ /run/mco-extensions/os-extensions-content-2995771807" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-4fb323b4-072b-4dce-89c1-0cad0e755527 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-e631a95e-3ecf-4c0c-8bd7-920d7c7e308c" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-6964299f-3587-4805-876f-fa0c3a71d5bf" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp bf5d76bc2f198236e5363181be5f781afbb2e11eb14b733379fca2aeaa91c024:/ /run/mco-extensions/os-extensions-content-2995771807" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3347489105" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-e631a95e-3ecf-4c0c-8bd7-920d7c7e308c" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1924011211" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-2e886eb0-420f-4563-95d5-1a4e050ba786" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-2e886eb0-420f-4563-95d5-1a4e050ba786" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1351716712" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-3b1f12fa-bd52-4fd3-a5d9-941967abd579" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-4fb323b4-072b-4dce-89c1-0cad0e755527" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-4fb323b4-072b-4dce-89c1-0cad0e755527" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2995771807" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 115c7e3d3ea566066b19aa64e75a2f513355b3f66e832a15772b333d2efc3e5d:/ /run/mco-extensions/os-extensions-content-263920212" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-4cbd970da6e5b60e7da6e8fd2a774e84 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-377e1e28-6156-4b53-96c8-279836641a42" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp c7b0db125fc6bc6928e9805136b0337bd8b3d72a455ad2b8dfba28e5d243f87c:/ /run/mco-extensions/os-extensions-content-1793250556" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e84b50eb479a6840413541080d7fda9785b82027468ded99084aaa3aa49dd845:/ /run/mco-extensions/os-extensions-content-3529564385" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e84b50eb479a6840413541080d7fda9785b82027468ded99084aaa3aa49dd845:/ /run/mco-extensions/os-extensions-content-3529564385" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e84b50eb479a6840413541080d7fda9785b82027468ded99084aaa3aa49dd845:/ /run/mco-extensions/os-extensions-content-3529564385" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-377e1e28-6156-4b53-96c8-279836641a42" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3529564385" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-377e1e28-6156-4b53-96c8-279836641a42 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp d55c9ec8f5cd5acdde5e19b2d383fbe39e3232281cad7f6b49d8fcbb3faed58d:/ /run/mco-extensions/os-extensions-content-2589428226" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-436f991a-c4a4-4761-b89a-143ad358c8b3" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-436f991a-c4a4-4761-b89a-143ad358c8b3" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 0f78e051fbcca69fc37a96b170247e72777e21c532e83bd0cc1e56e1a6093fc1:/ /run/mco-extensions/os-extensions-content-3100413063" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-436f991a-c4a4-4761-b89a-143ad358c8b3 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 0f78e051fbcca69fc37a96b170247e72777e21c532e83bd0cc1e56e1a6093fc1:/ /run/mco-extensions/os-extensions-content-3100413063" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp d55c9ec8f5cd5acdde5e19b2d383fbe39e3232281cad7f6b49d8fcbb3faed58d:/ /run/mco-extensions/os-extensions-content-2589428226" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3100413063" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1302926701" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-324a8dc6-1d8d-4ab1-aa42-d6b63821a735 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp d55c9ec8f5cd5acdde5e19b2d383fbe39e3232281cad7f6b49d8fcbb3faed58d:/ /run/mco-extensions/os-extensions-content-2589428226" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 0f78e051fbcca69fc37a96b170247e72777e21c532e83bd0cc1e56e1a6093fc1:/ /run/mco-extensions/os-extensions-content-3100413063" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2248767916" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-4cbd970da6e5b60e7da6e8fd2a774e84 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3829007920" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 3f6ebf04a58bac8aebc2ea4cf0a5ce06d1f91ff9951e5abe1aded216cb148f2c:/ /run/mco-extensions/os-extensions-content-3829007920" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-263920212" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-3e29f46f-d2b5-468b-a8fd-20706ac9b94f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 830a2035dd20fc2a83154f193f0e76ff7c13cc01275d0aa5a5e890ef04367a30:/ /run/mco-extensions/os-extensions-content-1799486965" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 830a2035dd20fc2a83154f193f0e76ff7c13cc01275d0aa5a5e890ef04367a30:/ /run/mco-extensions/os-extensions-content-1799486965" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 830a2035dd20fc2a83154f193f0e76ff7c13cc01275d0aa5a5e890ef04367a30:/ /run/mco-extensions/os-extensions-content-1799486965" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-7e218eb5-d8f0-418a-9130-6121dbf82284 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-3e29f46f-d2b5-468b-a8fd-20706ac9b94f quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 3f6ebf04a58bac8aebc2ea4cf0a5ce06d1f91ff9951e5abe1aded216cb148f2c:/ /run/mco-extensions/os-extensions-content-3829007920" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp d8b974a628068eb023dd36686678bf3aaa747da8db6ad590e53713e1fa55857b:/ /run/mco-extensions/os-extensions-content-1302926701" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 991489a2dcc4a16a4e5811c83c5571936e91c8ea462fda763ba7f140fbc6db00:/ /run/mco-extensions/os-extensions-content-2248767916" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-3e29f46f-d2b5-468b-a8fd-20706ac9b94f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 3f6ebf04a58bac8aebc2ea4cf0a5ce06d1f91ff9951e5abe1aded216cb148f2c:/ /run/mco-extensions/os-extensions-content-3829007920" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-7e218eb5-d8f0-418a-9130-6121dbf82284" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-79fbb659-1a22-4316-bf92-5647d9315892" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-7e218eb5-d8f0-418a-9130-6121dbf82284" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1799486965" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-309d3e2e-36de-44ec-92eb-35dfd63c4459" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 54dbe1106e9750342711ed4eda39f106ae339bbdad9f0811af88fb17c6f300e2:/ /run/mco-extensions/os-extensions-content-1099258250" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-b157e92c-c1ca-4f58-b8c5-a60e37b26e56" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-b157e92c-c1ca-4f58-b8c5-a60e37b26e56 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-b157e92c-c1ca-4f58-b8c5-a60e37b26e56" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 54dbe1106e9750342711ed4eda39f106ae339bbdad9f0811af88fb17c6f300e2:/ /run/mco-extensions/os-extensions-content-1099258250" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 54dbe1106e9750342711ed4eda39f106ae339bbdad9f0811af88fb17c6f300e2:/ /run/mco-extensions/os-extensions-content-1099258250" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1099258250" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-2691519b-1e1e-438f-b78f-9095a9845668 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-3b1f12fa-bd52-4fd3-a5d9-941967abd579 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 115c7e3d3ea566066b19aa64e75a2f513355b3f66e832a15772b333d2efc3e5d:/ /run/mco-extensions/os-extensions-content-263920212" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp dcab45651327df7e1ddfc7594436c7418b79626eae551b808d2d8d5f1718f7f3:/ /run/mco-extensions/os-extensions-content-1264693457" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 991489a2dcc4a16a4e5811c83c5571936e91c8ea462fda763ba7f140fbc6db00:/ /run/mco-extensions/os-extensions-content-2248767916" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 59402cd6a19634981bc92e9709656bbb2858f0796eafc92af85ca595e07a1bb2:/ /run/mco-extensions/os-extensions-content-2150504875" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-79fbb659-1a22-4316-bf92-5647d9315892 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 991489a2dcc4a16a4e5811c83c5571936e91c8ea462fda763ba7f140fbc6db00:/ /run/mco-extensions/os-extensions-content-2248767916" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 115c7e3d3ea566066b19aa64e75a2f513355b3f66e832a15772b333d2efc3e5d:/ /run/mco-extensions/os-extensions-content-263920212" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp dcab45651327df7e1ddfc7594436c7418b79626eae551b808d2d8d5f1718f7f3:/ /run/mco-extensions/os-extensions-content-1264693457" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-309d3e2e-36de-44ec-92eb-35dfd63c4459 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp dcab45651327df7e1ddfc7594436c7418b79626eae551b808d2d8d5f1718f7f3:/ /run/mco-extensions/os-extensions-content-1264693457" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-bb67e239-79ab-4520-b3c9-150e4a08af21" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 9636361b27c813515ade094319ef4dbbce88193f063a321e44254d4c6fd5a506:/ /run/mco-extensions/os-extensions-content-537063110" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-537063110" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-bb67e239-79ab-4520-b3c9-150e4a08af21" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 9636361b27c813515ade094319ef4dbbce88193f063a321e44254d4c6fd5a506:/ /run/mco-extensions/os-extensions-content-537063110" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-9ec419e6-d7e5-4fce-8c48-b1c6b2d803d1 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-bb67e239-79ab-4520-b3c9-150e4a08af21 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2589428226" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 9636361b27c813515ade094319ef4dbbce88193f063a321e44254d4c6fd5a506:/ /run/mco-extensions/os-extensions-content-537063110" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 73d292e9bf0a95e269cfe463ee70b201f4199bf4e05b1d04a06b6bfbb0a76c26:/ /run/mco-extensions/os-extensions-content-1482825671" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-ec74942e-9507-4069-b138-7a39eda1e3f8 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 874bce595d7496cb21ea2dc9dd37912691db03e6417317206dff28c8c164fb2c:/ /run/mco-extensions/os-extensions-content-1794735781" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-9ec419e6-d7e5-4fce-8c48-b1c6b2d803d1" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1482825671" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 73d292e9bf0a95e269cfe463ee70b201f4199bf4e05b1d04a06b6bfbb0a76c26:/ /run/mco-extensions/os-extensions-content-1482825671" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 73d292e9bf0a95e269cfe463ee70b201f4199bf4e05b1d04a06b6bfbb0a76c26:/ /run/mco-extensions/os-extensions-content-1482825671" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-9ec419e6-d7e5-4fce-8c48-b1c6b2d803d1" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 730bc932a5d43126052d85ac5b274b34bdbbfa37e8a04a3b81cc30d1ea08f784:/ /run/mco-extensions/os-extensions-content-1351716712" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-9251fc32-8127-4e4d-987a-df1b52cf5ab2 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 147ac6db8fa2728d68c02d1281c468afd099aa41e69f1646ebec95eadd3c31dc:/ /run/mco-extensions/os-extensions-content-1534315093" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-324a8dc6-1d8d-4ab1-aa42-d6b63821a735" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-9251fc32-8127-4e4d-987a-df1b52cf5ab2" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 147ac6db8fa2728d68c02d1281c468afd099aa41e69f1646ebec95eadd3c31dc:/ /run/mco-extensions/os-extensions-content-1534315093" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-9251fc32-8127-4e4d-987a-df1b52cf5ab2" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 147ac6db8fa2728d68c02d1281c468afd099aa41e69f1646ebec95eadd3c31dc:/ /run/mco-extensions/os-extensions-content-1534315093" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 730bc932a5d43126052d85ac5b274b34bdbbfa37e8a04a3b81cc30d1ea08f784:/ /run/mco-extensions/os-extensions-content-1351716712" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1534315093" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-324a8dc6-1d8d-4ab1-aa42-d6b63821a735" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-ec74942e-9507-4069-b138-7a39eda1e3f8" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 6d23ec21594fc585a3c0e04c5516928f41387a441edf69152c1ca288c365dbae:/ /run/mco-extensions/os-extensions-content-2187735757" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 6d23ec21594fc585a3c0e04c5516928f41387a441edf69152c1ca288c365dbae:/ /run/mco-extensions/os-extensions-content-2187735757" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-7e320778-594e-4c11-a10b-8338d82095ca" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 579581f6843573b9d0b77a2606643f996f2b7365be49a9faf531e71d68b541d1:/ /run/mco-extensions/os-extensions-content-2091799753" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 579581f6843573b9d0b77a2606643f996f2b7365be49a9faf531e71d68b541d1:/ /run/mco-extensions/os-extensions-content-2091799753" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-3eeacd0f-9e15-4944-bd30-77f2bd4839a2 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 579581f6843573b9d0b77a2606643f996f2b7365be49a9faf531e71d68b541d1:/ /run/mco-extensions/os-extensions-content-2091799753" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-3eeacd0f-9e15-4944-bd30-77f2bd4839a2" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 6d23ec21594fc585a3c0e04c5516928f41387a441edf69152c1ca288c365dbae:/ /run/mco-extensions/os-extensions-content-2187735757" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2187735757" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-3eeacd0f-9e15-4944-bd30-77f2bd4839a2" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2091799753" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-7e320778-594e-4c11-a10b-8338d82095ca" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-7e320778-594e-4c11-a10b-8338d82095ca quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-4cbd970da6e5b60e7da6e8fd2a774e84 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1794735781" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 874bce595d7496cb21ea2dc9dd37912691db03e6417317206dff28c8c164fb2c:/ /run/mco-extensions/os-extensions-content-1794735781" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 264a81f5720d4121191b7675a474df9600628b2d36f51f89e434d29f493b8d96:/ /run/mco-extensions/os-extensions-content-761669233" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 264a81f5720d4121191b7675a474df9600628b2d36f51f89e434d29f493b8d96:/ /run/mco-extensions/os-extensions-content-761669233" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 59402cd6a19634981bc92e9709656bbb2858f0796eafc92af85ca595e07a1bb2:/ /run/mco-extensions/os-extensions-content-2150504875" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-2691519b-1e1e-438f-b78f-9095a9845668" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 59402cd6a19634981bc92e9709656bbb2858f0796eafc92af85ca595e07a1bb2:/ /run/mco-extensions/os-extensions-content-2150504875" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-ba883cc1-fd1c-4cdc-9735-072f6cf62bb1" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-e765e15c-67d5-4d41-819b-7e13499fe108 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp c7b0db125fc6bc6928e9805136b0337bd8b3d72a455ad2b8dfba28e5d243f87c:/ /run/mco-extensions/os-extensions-content-1793250556" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-ba883cc1-fd1c-4cdc-9735-072f6cf62bb1 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 7e558c67ad98f80f368ce123a80e74678d22367e301157531cdad207bad00e9d:/ /run/mco-extensions/os-extensions-content-4294369208" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-e765e15c-67d5-4d41-819b-7e13499fe108" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp c7b0db125fc6bc6928e9805136b0337bd8b3d72a455ad2b8dfba28e5d243f87c:/ /run/mco-extensions/os-extensions-content-1793250556" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 7e558c67ad98f80f368ce123a80e74678d22367e301157531cdad207bad00e9d:/ /run/mco-extensions/os-extensions-content-4294369208" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 7e558c67ad98f80f368ce123a80e74678d22367e301157531cdad207bad00e9d:/ /run/mco-extensions/os-extensions-content-4294369208" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-98c0dffe-a696-4a60-a666-789740c5b5b4 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2150504875" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp d8b974a628068eb023dd36686678bf3aaa747da8db6ad590e53713e1fa55857b:/ /run/mco-extensions/os-extensions-content-1302926701" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp d8b974a628068eb023dd36686678bf3aaa747da8db6ad590e53713e1fa55857b:/ /run/mco-extensions/os-extensions-content-1302926701" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-e765e15c-67d5-4d41-819b-7e13499fe108" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-98c0dffe-a696-4a60-a666-789740c5b5b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-98c0dffe-a696-4a60-a666-789740c5b5b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp f00cd4d57aee57d7f588adbf3e41a0eeaade16074f6d85f03113269d432c9c80:/ /run/mco-extensions/os-extensions-content-1467377571" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-6e4efeac-30ae-4cf8-8dc8-4f8c83a93cd8" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4294369208" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp f00cd4d57aee57d7f588adbf3e41a0eeaade16074f6d85f03113269d432c9c80:/ /run/mco-extensions/os-extensions-content-1467377571" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1467377571" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-d24a7efc-9f79-44de-8395-ce5d1a47ec6f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-6e4efeac-30ae-4cf8-8dc8-4f8c83a93cd8 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp f00cd4d57aee57d7f588adbf3e41a0eeaade16074f6d85f03113269d432c9c80:/ /run/mco-extensions/os-extensions-content-1467377571" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 14d4e9603cb0b442be500487bbc9d5560a87a4fd74667123d24607d18b1ad846:/ /run/mco-extensions/os-extensions-content-2592177178" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 14d4e9603cb0b442be500487bbc9d5560a87a4fd74667123d24607d18b1ad846:/ /run/mco-extensions/os-extensions-content-2592177178" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 14d4e9603cb0b442be500487bbc9d5560a87a4fd74667123d24607d18b1ad846:/ /run/mco-extensions/os-extensions-content-2592177178" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-81d0c52f-b70e-4c15-ad73-7afaa7ccbaef quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2592177178" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-81d0c52f-b70e-4c15-ad73-7afaa7ccbaef" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-81d0c52f-b70e-4c15-ad73-7afaa7ccbaef" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-1ef94413-bd0e-43dc-b090-b6b2b70c675e" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-5a2d881e-3474-47fa-8c11-613369160353" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-5a2d881e-3474-47fa-8c11-613369160353 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1525974171" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp be3f5b08b98f64ad01336106ce6990e3422e6c605aabe18b6015a639906b30ab:/ /run/mco-extensions/os-extensions-content-1525974171" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp be3f5b08b98f64ad01336106ce6990e3422e6c605aabe18b6015a639906b30ab:/ /run/mco-extensions/os-extensions-content-1525974171" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp be3f5b08b98f64ad01336106ce6990e3422e6c605aabe18b6015a639906b30ab:/ /run/mco-extensions/os-extensions-content-1525974171" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-5a2d881e-3474-47fa-8c11-613369160353" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp f05c7f611bb3e58d88c8b57826554278bc2cb792d607031de052b2192a9d40a7:/ /run/mco-extensions/os-extensions-content-1114621970" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-d24a7efc-9f79-44de-8395-ce5d1a47ec6f quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 4b67c70fa1ec780bf796d9ee8b48be4f1ab02cb08a159ad13bf4c0673938dee3:/ /run/mco-extensions/os-extensions-content-4080577587" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp f05c7f611bb3e58d88c8b57826554278bc2cb792d607031de052b2192a9d40a7:/ /run/mco-extensions/os-extensions-content-1114621970" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp f05c7f611bb3e58d88c8b57826554278bc2cb792d607031de052b2192a9d40a7:/ /run/mco-extensions/os-extensions-content-1114621970" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 4b67c70fa1ec780bf796d9ee8b48be4f1ab02cb08a159ad13bf4c0673938dee3:/ /run/mco-extensions/os-extensions-content-4080577587" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-d24a7efc-9f79-44de-8395-ce5d1a47ec6f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-1ef94413-bd0e-43dc-b090-b6b2b70c675e quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1114621970" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 4b67c70fa1ec780bf796d9ee8b48be4f1ab02cb08a159ad13bf4c0673938dee3:/ /run/mco-extensions/os-extensions-content-4080577587" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-1ef94413-bd0e-43dc-b090-b6b2b70c675e" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-21a858f0-bf05-4ba0-9b36-2cedfeaabab6 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4080577587" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp d6c9465bf5d67ecc9c2d0bee015ae6fbbb0453336cba704a7d4a4cf13dd88b3b:/ /run/mco-extensions/os-extensions-content-4143737185" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-4f7bc662-5eb8-4036-a882-e9a02e88d9fe" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3768349475" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-4f7bc662-5eb8-4036-a882-e9a02e88d9fe quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp d6c9465bf5d67ecc9c2d0bee015ae6fbbb0453336cba704a7d4a4cf13dd88b3b:/ /run/mco-extensions/os-extensions-content-4143737185" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 12a3e848efdb6c4bb6caf8f044e506d11d0287b55dba05dd77a8ea5a16b7ae8c:/ /run/mco-extensions/os-extensions-content-3768349475" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp d6c9465bf5d67ecc9c2d0bee015ae6fbbb0453336cba704a7d4a4cf13dd88b3b:/ /run/mco-extensions/os-extensions-content-4143737185" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 25de11dc7478559e2e9b3cf1a34a01e97016820c60ce95686333973a981308eb:/ /run/mco-extensions/os-extensions-content-3852076631" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-2ad8bcfc-faf7-4f26-9a62-19fcd62ce1e9 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 25de11dc7478559e2e9b3cf1a34a01e97016820c60ce95686333973a981308eb:/ /run/mco-extensions/os-extensions-content-3852076631" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 25de11dc7478559e2e9b3cf1a34a01e97016820c60ce95686333973a981308eb:/ /run/mco-extensions/os-extensions-content-3852076631" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 12a3e848efdb6c4bb6caf8f044e506d11d0287b55dba05dd77a8ea5a16b7ae8c:/ /run/mco-extensions/os-extensions-content-3768349475" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 12a3e848efdb6c4bb6caf8f044e506d11d0287b55dba05dd77a8ea5a16b7ae8c:/ /run/mco-extensions/os-extensions-content-3768349475" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-4f7bc662-5eb8-4036-a882-e9a02e88d9fe" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3852076631" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4143737185" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-21a858f0-bf05-4ba0-9b36-2cedfeaabab6" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-2ad8bcfc-faf7-4f26-9a62-19fcd62ce1e9" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-2ad8bcfc-faf7-4f26-9a62-19fcd62ce1e9" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-a781a4d9137a0f15fef9e6beb3ce0cca -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-21a858f0-bf05-4ba0-9b36-2cedfeaabab6" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 93a78a8c878f9dbeb7df197e7c68f558d48f161a3927880cb5465259a38d0c59:/ /run/mco-extensions/os-extensions-content-4263065885" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 93a78a8c878f9dbeb7df197e7c68f558d48f161a3927880cb5465259a38d0c59:/ /run/mco-extensions/os-extensions-content-4263065885" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-7ccc168b-46f0-4651-90e5-84672bc19455 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 93a78a8c878f9dbeb7df197e7c68f558d48f161a3927880cb5465259a38d0c59:/ /run/mco-extensions/os-extensions-content-4263065885" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-7ccc168b-46f0-4651-90e5-84672bc19455" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-7ccc168b-46f0-4651-90e5-84672bc19455" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4263065885" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e9b70dc6724fae8ddd6553f6f1f48b92c45853910c5f31261d3dc700f8eba6f5:/ /run/mco-extensions/os-extensions-content-761949112" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e9b70dc6724fae8ddd6553f6f1f48b92c45853910c5f31261d3dc700f8eba6f5:/ /run/mco-extensions/os-extensions-content-761949112" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e9b70dc6724fae8ddd6553f6f1f48b92c45853910c5f31261d3dc700f8eba6f5:/ /run/mco-extensions/os-extensions-content-761949112" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-892a75cc-fc88-4faf-bd87-298a72984df8 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-761949112" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-892a75cc-fc88-4faf-bd87-298a72984df8" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-892a75cc-fc88-4faf-bd87-298a72984df8" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 41065c37c22e3aff6f17f4de8d2b060375acfdc85229ccaeadcb3cdc05745cd8:/ /run/mco-extensions/os-extensions-content-210039171" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 41065c37c22e3aff6f17f4de8d2b060375acfdc85229ccaeadcb3cdc05745cd8:/ /run/mco-extensions/os-extensions-content-210039171" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 41065c37c22e3aff6f17f4de8d2b060375acfdc85229ccaeadcb3cdc05745cd8:/ /run/mco-extensions/os-extensions-content-210039171" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-2c93625e-8941-4094-8be5-2640ff4eae46 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-2c93625e-8941-4094-8be5-2640ff4eae46" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-2c93625e-8941-4094-8be5-2640ff4eae46" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-210039171" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:6a962ad9b7608d63e6eae9caf5a289cb09c06828d81bb610368d7b137860a740" contains 13 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:28a5aeb02ec9a11295610d314aa70f441d51d9326d3e9840843375dd5292305a" contains 23 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


5. Deployment: machine-config-daemon
  ID: 10753226-f26c-40a1-bd88-a9b5d10e88fe
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.55

  Risk Breakdown:

    * Policy Violations:
         Score: 1.90
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-mc-addInheritableCapabilities" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/configure-ovs.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/containers/policy.json" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-vsphere-disable-tx-udp-tnl" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/pre-up.d/10-ofport-request.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/containers/registries.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/containers/storage.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:78409cd899d99de57fafd94176a2dfdd81749bf3bce2a20463767322a6957fe1" contains 7 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:d4ebb2e827b8b5ceadeaae544094c2b2b29c4e83b1413293ae24fa50e4a27db3" contains 17 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


6. Deployment: machine-config-daemon
  ID: f830aa04-a181-4cff-a833-257848f52d10
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.55

  Risk Breakdown:

    * Policy Violations:
         Score: 1.90
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2347449169" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1226496250" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3968130012" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2676134741" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-978012525" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-181045320" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2456952265" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3061737250" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1244600043" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1471873573" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2223266077" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3086647340" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:78409cd899d99de57fafd94176a2dfdd81749bf3bce2a20463767322a6957fe1" contains 7 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:d4ebb2e827b8b5ceadeaae544094c2b2b29c4e83b1413293ae24fa50e4a27db3" contains 17 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


7. Deployment: machine-config-daemon
  ID: 9d1c5993-6b0c-4b44-a554-51bb8c623975
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.55

  Risk Breakdown:

    * Policy Violations:
         Score: 1.90
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-a3f8483dbf0c4521263c31ead064ccc2 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 0eb143b52a63f9b24100e7a63451034f95d870ec1a8ca5d658221f49e458a3db:/ /run/mco-extensions/os-extensions-content-2508008557" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-2617d713-05d9-4e42-b440-7c11f2506419 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 7fddc584f422890aa2857c0492256423d81d28c65e7574e917e3df6d310a0a82:/ /run/mco-extensions/os-extensions-content-1904533478" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 7fddc584f422890aa2857c0492256423d81d28c65e7574e917e3df6d310a0a82:/ /run/mco-extensions/os-extensions-content-1904533478" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-73621c20-3d7b-411b-8253-e1d5142e2ce3 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 0eb143b52a63f9b24100e7a63451034f95d870ec1a8ca5d658221f49e458a3db:/ /run/mco-extensions/os-extensions-content-2508008557" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 0eb143b52a63f9b24100e7a63451034f95d870ec1a8ca5d658221f49e458a3db:/ /run/mco-extensions/os-extensions-content-2508008557" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 7fddc584f422890aa2857c0492256423d81d28c65e7574e917e3df6d310a0a82:/ /run/mco-extensions/os-extensions-content-1904533478" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-2617d713-05d9-4e42-b440-7c11f2506419" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-73621c20-3d7b-411b-8253-e1d5142e2ce3" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1904533478" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2508008557" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-73621c20-3d7b-411b-8253-e1d5142e2ce3" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-2617d713-05d9-4e42-b440-7c11f2506419" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp f23d7c08c5a7e4f676da2d79adb94f6a54ad1e889e4a85deadaff0a28475a5ba:/ /run/mco-extensions/os-extensions-content-1181592016" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-a3f8483dbf0c4521263c31ead064ccc2 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp f23d7c08c5a7e4f676da2d79adb94f6a54ad1e889e4a85deadaff0a28475a5ba:/ /run/mco-extensions/os-extensions-content-1181592016" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp f23d7c08c5a7e4f676da2d79adb94f6a54ad1e889e4a85deadaff0a28475a5ba:/ /run/mco-extensions/os-extensions-content-1181592016" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-923a6c9d-67b9-4cf3-8df2-46b05dc87264 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-923a6c9d-67b9-4cf3-8df2-46b05dc87264" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1181592016" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-923a6c9d-67b9-4cf3-8df2-46b05dc87264" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp d12c0d0f9eeae0d955a1ce0caac71e449f59beec7479d54a10f6bf808102be29:/ /run/mco-extensions/os-extensions-content-554946986" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-5f91deb4-c099-48d3-8948-8d201319f636 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp d12c0d0f9eeae0d955a1ce0caac71e449f59beec7479d54a10f6bf808102be29:/ /run/mco-extensions/os-extensions-content-554946986" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp d12c0d0f9eeae0d955a1ce0caac71e449f59beec7479d54a10f6bf808102be29:/ /run/mco-extensions/os-extensions-content-554946986" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-554946986" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-5f91deb4-c099-48d3-8948-8d201319f636" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-5f91deb4-c099-48d3-8948-8d201319f636" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-253e5565-164e-49f7-8d8b-d73ff9dc634f quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 2865b552e3492ff43a6bb0248d709228b3466146802728d634cfdb153114208f:/ /run/mco-extensions/os-extensions-content-1461155189" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 2865b552e3492ff43a6bb0248d709228b3466146802728d634cfdb153114208f:/ /run/mco-extensions/os-extensions-content-1461155189" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp f9ebd4a8ad3fbaddaf47f82f6dedd4a61a1c3e9a6342420fb5093dc1fbfa33de:/ /run/mco-extensions/os-extensions-content-429373735" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp f9ebd4a8ad3fbaddaf47f82f6dedd4a61a1c3e9a6342420fb5093dc1fbfa33de:/ /run/mco-extensions/os-extensions-content-429373735" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 2865b552e3492ff43a6bb0248d709228b3466146802728d634cfdb153114208f:/ /run/mco-extensions/os-extensions-content-1461155189" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp f9ebd4a8ad3fbaddaf47f82f6dedd4a61a1c3e9a6342420fb5093dc1fbfa33de:/ /run/mco-extensions/os-extensions-content-429373735" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-f2c7d86a-ac3b-40df-b61c-f1a3106a46d9 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-429373735" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-253e5565-164e-49f7-8d8b-d73ff9dc634f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-f2c7d86a-ac3b-40df-b61c-f1a3106a46d9" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-f2c7d86a-ac3b-40df-b61c-f1a3106a46d9" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1461155189" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-253e5565-164e-49f7-8d8b-d73ff9dc634f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp f18436f3e8aa00a4d88f389c5b900b3eed2a57c7ca401f38ecd91eed718f30ac:/ /run/mco-extensions/os-extensions-content-3317063023" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-4d8c0138-9737-40fb-98db-c7434a718d66 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp b3c87b28c554c6d26d962f8b4dd8a088da64d37d2dd71b5a3f30175d3b53927b:/ /run/mco-extensions/os-extensions-content-20191669" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp b3c87b28c554c6d26d962f8b4dd8a088da64d37d2dd71b5a3f30175d3b53927b:/ /run/mco-extensions/os-extensions-content-20191669" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp b3c87b28c554c6d26d962f8b4dd8a088da64d37d2dd71b5a3f30175d3b53927b:/ /run/mco-extensions/os-extensions-content-20191669" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-4d8c0138-9737-40fb-98db-c7434a718d66" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-20191669" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-4d8c0138-9737-40fb-98db-c7434a718d66" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-86e20a67-c669-41d8-ac3a-655677a6f14b quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp f18436f3e8aa00a4d88f389c5b900b3eed2a57c7ca401f38ecd91eed718f30ac:/ /run/mco-extensions/os-extensions-content-3317063023" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 494fcc571b4f00d6d2f1d6e03e0f6ca1449c4678ae608b395d170070b6d0734e:/ /run/mco-extensions/os-extensions-content-1362858070" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-0ead2000-e03c-455f-aa9c-8b380ce8fc24 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 494fcc571b4f00d6d2f1d6e03e0f6ca1449c4678ae608b395d170070b6d0734e:/ /run/mco-extensions/os-extensions-content-1362858070" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 494fcc571b4f00d6d2f1d6e03e0f6ca1449c4678ae608b395d170070b6d0734e:/ /run/mco-extensions/os-extensions-content-1362858070" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 60455e7afc73fd9fa3bfcaedaf9aef2509457c133d0f56b232b3674d6b8224d1:/ /run/mco-extensions/os-extensions-content-2716880283" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-0ead2000-e03c-455f-aa9c-8b380ce8fc24" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1362858070" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-0ead2000-e03c-455f-aa9c-8b380ce8fc24" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 373e40335052709e623889b8c23d24f67e50b49a655a7399a59dcab761979b9a:/ /run/mco-extensions/os-extensions-content-366374246" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-b9db22d4-f23b-49ad-ab39-91e5c5e4748f quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 60455e7afc73fd9fa3bfcaedaf9aef2509457c133d0f56b232b3674d6b8224d1:/ /run/mco-extensions/os-extensions-content-2716880283" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 373e40335052709e623889b8c23d24f67e50b49a655a7399a59dcab761979b9a:/ /run/mco-extensions/os-extensions-content-366374246" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 373e40335052709e623889b8c23d24f67e50b49a655a7399a59dcab761979b9a:/ /run/mco-extensions/os-extensions-content-366374246" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-b9db22d4-f23b-49ad-ab39-91e5c5e4748f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-b9db22d4-f23b-49ad-ab39-91e5c5e4748f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-366374246" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 60455e7afc73fd9fa3bfcaedaf9aef2509457c133d0f56b232b3674d6b8224d1:/ /run/mco-extensions/os-extensions-content-2716880283" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-09706d42-a4c7-4439-b472-4f894bb0a060 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2716880283" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-a3f8483dbf0c4521263c31ead064ccc2 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-09706d42-a4c7-4439-b472-4f894bb0a060" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp f18436f3e8aa00a4d88f389c5b900b3eed2a57c7ca401f38ecd91eed718f30ac:/ /run/mco-extensions/os-extensions-content-3317063023" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-09706d42-a4c7-4439-b472-4f894bb0a060" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-86e20a67-c669-41d8-ac3a-655677a6f14b" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3317063023" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-86e20a67-c669-41d8-ac3a-655677a6f14b" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 45dbdc813b395f79e104c31d9575ec2ba4defcf26e557f9d38ba143c68e2eea8:/ /run/mco-extensions/os-extensions-content-4232280439" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-b76ba20a-5050-49bb-a506-3a4a9fee8f20 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 45dbdc813b395f79e104c31d9575ec2ba4defcf26e557f9d38ba143c68e2eea8:/ /run/mco-extensions/os-extensions-content-4232280439" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 45dbdc813b395f79e104c31d9575ec2ba4defcf26e557f9d38ba143c68e2eea8:/ /run/mco-extensions/os-extensions-content-4232280439" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4232280439" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-b76ba20a-5050-49bb-a506-3a4a9fee8f20" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-b76ba20a-5050-49bb-a506-3a4a9fee8f20" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-615d4343925c345410d25a144e7aea2c -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:78409cd899d99de57fafd94176a2dfdd81749bf3bce2a20463767322a6957fe1" contains 7 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:d4ebb2e827b8b5ceadeaae544094c2b2b29c4e83b1413293ae24fa50e4a27db3" contains 17 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


8. Deployment: machine-config-daemon
  ID: bf56342d-f5a6-441e-9136-6103f3a4d240
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.55

  Risk Breakdown:

    * Policy Violations:
         Score: 1.90
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-0fa986564dacf20314a6503f0c153db4 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-f733f607453dfeffa81fa26415a80560 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-f733f607453dfeffa81fa26415a80560 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-f733f607453dfeffa81fa26415a80560 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-0fa986564dacf20314a6503f0c153db4 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-0fa986564dacf20314a6503f0c153db4 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-f733f607453dfeffa81fa26415a80560 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-f733f607453dfeffa81fa26415a80560 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:78409cd899d99de57fafd94176a2dfdd81749bf3bce2a20463767322a6957fe1" contains 7 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:d4ebb2e827b8b5ceadeaae544094c2b2b29c4e83b1413293ae24fa50e4a27db3" contains 17 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


9. Deployment: machine-config-daemon
  ID: fb33f126-cb08-434f-8cd8-8a6f13b099cd
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.55

  Risk Breakdown:

    * Policy Violations:
         Score: 1.90
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)
           - systemctl Execution (severity: Low)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "podman" with args "cp 60af06d9be553bd7cc5a45dbd54a1fb30dcb16f617c34e47f5f6a36b9cb1da67:/ /run/mco-extensions/os-extensions-content-2207135797" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-a2cdb464-1c8c-4f1f-99f5-69cc75ddcd35 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-a2cdb464-1c8c-4f1f-99f5-69cc75ddcd35" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp d336bb1eb47c2d3bd699c55af118b81475d587f590706dcf30a01bc4c863cdde:/ /run/mco-extensions/os-extensions-content-2002612154" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2002612154" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp d336bb1eb47c2d3bd699c55af118b81475d587f590706dcf30a01bc4c863cdde:/ /run/mco-extensions/os-extensions-content-2002612154" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp d336bb1eb47c2d3bd699c55af118b81475d587f590706dcf30a01bc4c863cdde:/ /run/mco-extensions/os-extensions-content-2002612154" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-a2cdb464-1c8c-4f1f-99f5-69cc75ddcd35" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2207135797" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-c5c6cb2e-b06b-40c1-98ec-f337dec9a697" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-c5c6cb2e-b06b-40c1-98ec-f337dec9a697" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 68aa45885ed7b76662172118a9e6e038922f8648dd4ed91db917cf5f20c9c006:/ /run/mco-extensions/os-extensions-content-3883335540" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 68aa45885ed7b76662172118a9e6e038922f8648dd4ed91db917cf5f20c9c006:/ /run/mco-extensions/os-extensions-content-3883335540" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 68aa45885ed7b76662172118a9e6e038922f8648dd4ed91db917cf5f20c9c006:/ /run/mco-extensions/os-extensions-content-3883335540" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-99946c6f-a03f-4707-b9f6-cda7551050ea quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-99946c6f-a03f-4707-b9f6-cda7551050ea" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2783807006" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3883335540" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-70f974cd-0206-4ed3-9fa1-3fb320bf9bb6 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e4765cdbcd119b60f3a08296d9dbf28a3830cd8fb9dfda51aa4491a1a072cc9a:/ /run/mco-extensions/os-extensions-content-2783807006" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-99946c6f-a03f-4707-b9f6-cda7551050ea" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e4765cdbcd119b60f3a08296d9dbf28a3830cd8fb9dfda51aa4491a1a072cc9a:/ /run/mco-extensions/os-extensions-content-2783807006" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e4765cdbcd119b60f3a08296d9dbf28a3830cd8fb9dfda51aa4491a1a072cc9a:/ /run/mco-extensions/os-extensions-content-2783807006" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-70f974cd-0206-4ed3-9fa1-3fb320bf9bb6" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 37d03a061e3f23930edfb9998bd16c8bfd0e780b470d2e19d52db1f78de20baa:/ /run/mco-extensions/os-extensions-content-361858578" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-34057eaf-8c6c-4e37-9385-4991d5d9e40d quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 37d03a061e3f23930edfb9998bd16c8bfd0e780b470d2e19d52db1f78de20baa:/ /run/mco-extensions/os-extensions-content-361858578" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-70f974cd-0206-4ed3-9fa1-3fb320bf9bb6" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 37d03a061e3f23930edfb9998bd16c8bfd0e780b470d2e19d52db1f78de20baa:/ /run/mco-extensions/os-extensions-content-361858578" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-34057eaf-8c6c-4e37-9385-4991d5d9e40d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-361858578" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-34057eaf-8c6c-4e37-9385-4991d5d9e40d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-7d0e5b7f5b10497a44fe5df019367536 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-c5c6cb2e-b06b-40c1-98ec-f337dec9a697 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 60af06d9be553bd7cc5a45dbd54a1fb30dcb16f617c34e47f5f6a36b9cb1da67:/ /run/mco-extensions/os-extensions-content-2207135797" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 60af06d9be553bd7cc5a45dbd54a1fb30dcb16f617c34e47f5f6a36b9cb1da67:/ /run/mco-extensions/os-extensions-content-2207135797" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-041927dd-9264-46d0-8ad4-eec7627e973d quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e8fc4fc8e3f00749abacf90ca76a6d847e2904bde38923f640ab7e0c9b48f6db:/ /run/mco-extensions/os-extensions-content-3414077104" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e8fc4fc8e3f00749abacf90ca76a6d847e2904bde38923f640ab7e0c9b48f6db:/ /run/mco-extensions/os-extensions-content-3414077104" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e8fc4fc8e3f00749abacf90ca76a6d847e2904bde38923f640ab7e0c9b48f6db:/ /run/mco-extensions/os-extensions-content-3414077104" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3414077104" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-041927dd-9264-46d0-8ad4-eec7627e973d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-041927dd-9264-46d0-8ad4-eec7627e973d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-c04d7986-c7cf-4584-968f-f5e4a8ee7d52 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 5f3d75ea4146cf41df5a3e753295878c9764afc1a4a281bdde1667311554aa29:/ /run/mco-extensions/os-extensions-content-2650381418" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 5f3d75ea4146cf41df5a3e753295878c9764afc1a4a281bdde1667311554aa29:/ /run/mco-extensions/os-extensions-content-2650381418" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 5f3d75ea4146cf41df5a3e753295878c9764afc1a4a281bdde1667311554aa29:/ /run/mco-extensions/os-extensions-content-2650381418" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-c04d7986-c7cf-4584-968f-f5e4a8ee7d52" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-c04d7986-c7cf-4584-968f-f5e4a8ee7d52" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2650381418" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-d4535bb9-e7c6-4be2-8d84-2ab25c402278 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 79a8111f66a497f0edcb875e07f0834ee28574ecb7122833ae70925cd0a8f7c5:/ /run/mco-extensions/os-extensions-content-3245087373" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 79a8111f66a497f0edcb875e07f0834ee28574ecb7122833ae70925cd0a8f7c5:/ /run/mco-extensions/os-extensions-content-3245087373" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 79a8111f66a497f0edcb875e07f0834ee28574ecb7122833ae70925cd0a8f7c5:/ /run/mco-extensions/os-extensions-content-3245087373" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-d4535bb9-e7c6-4be2-8d84-2ab25c402278" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e81b8be3654e657ae0b46aa7c5ba766dc82259d1580d179901df482e6fc5675a:/ /run/mco-extensions/os-extensions-content-3896369929" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3245087373" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-d4535bb9-e7c6-4be2-8d84-2ab25c402278" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e81b8be3654e657ae0b46aa7c5ba766dc82259d1580d179901df482e6fc5675a:/ /run/mco-extensions/os-extensions-content-3896369929" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-56f2abf4-eee6-4370-81c8-ac4484bda738 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e81b8be3654e657ae0b46aa7c5ba766dc82259d1580d179901df482e6fc5675a:/ /run/mco-extensions/os-extensions-content-3896369929" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-56f2abf4-eee6-4370-81c8-ac4484bda738" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-56f2abf4-eee6-4370-81c8-ac4484bda738" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3896369929" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp ffd3e503bc7a7f9d1cd1602bc3a67e16c2402159a40783519c6b84de9260361b:/ /run/mco-extensions/os-extensions-content-2235894928" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-b43ab1cc-b71d-426e-9f2b-7d24008a1817 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp ffd3e503bc7a7f9d1cd1602bc3a67e16c2402159a40783519c6b84de9260361b:/ /run/mco-extensions/os-extensions-content-2235894928" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp ffd3e503bc7a7f9d1cd1602bc3a67e16c2402159a40783519c6b84de9260361b:/ /run/mco-extensions/os-extensions-content-2235894928" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-b43ab1cc-b71d-426e-9f2b-7d24008a1817" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2235894928" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-b43ab1cc-b71d-426e-9f2b-7d24008a1817" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-583efd5e-b774-4f12-aa34-f26763eed5e2 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 57c9fd0f5044fbb26501102c5fabc1581718b293105c3a09f647b77b493e2c49:/ /run/mco-extensions/os-extensions-content-758469727" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 57c9fd0f5044fbb26501102c5fabc1581718b293105c3a09f647b77b493e2c49:/ /run/mco-extensions/os-extensions-content-758469727" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 57c9fd0f5044fbb26501102c5fabc1581718b293105c3a09f647b77b493e2c49:/ /run/mco-extensions/os-extensions-content-758469727" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-758469727" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-583efd5e-b774-4f12-aa34-f26763eed5e2" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-583efd5e-b774-4f12-aa34-f26763eed5e2" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-7d0e5b7f5b10497a44fe5df019367536 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp cbcd624ec0921dc50c1e6eef4d5ce7329c155c1f81daa166bdc29a7d62c12b96:/ /run/mco-extensions/os-extensions-content-29468080" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-ebc6fc49-2cd3-4991-9282-7231e3e1c039 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp cbcd624ec0921dc50c1e6eef4d5ce7329c155c1f81daa166bdc29a7d62c12b96:/ /run/mco-extensions/os-extensions-content-29468080" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp cbcd624ec0921dc50c1e6eef4d5ce7329c155c1f81daa166bdc29a7d62c12b96:/ /run/mco-extensions/os-extensions-content-29468080" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-29468080" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-ebc6fc49-2cd3-4991-9282-7231e3e1c039" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-ebc6fc49-2cd3-4991-9282-7231e3e1c039" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-7ed00af5-335a-49d3-83b9-32cf1ac709c2 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 40ceb5f3483203ff93e3317b3ed75d9b71dd8580823ed3266b9837391a6cf459:/ /run/mco-extensions/os-extensions-content-2663909776" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 40ceb5f3483203ff93e3317b3ed75d9b71dd8580823ed3266b9837391a6cf459:/ /run/mco-extensions/os-extensions-content-2663909776" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 40ceb5f3483203ff93e3317b3ed75d9b71dd8580823ed3266b9837391a6cf459:/ /run/mco-extensions/os-extensions-content-2663909776" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2663909776" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-7ed00af5-335a-49d3-83b9-32cf1ac709c2" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-7ed00af5-335a-49d3-83b9-32cf1ac709c2" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-d1f3ee06-7328-45d6-aa00-5ba8673639ce quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 65d861dffa594d914f0ed351254e851992632b28ab1d9b1e19810002bd8ecf93:/ /run/mco-extensions/os-extensions-content-1524627663" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 65d861dffa594d914f0ed351254e851992632b28ab1d9b1e19810002bd8ecf93:/ /run/mco-extensions/os-extensions-content-1524627663" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-d1f3ee06-7328-45d6-aa00-5ba8673639ce" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-d1f3ee06-7328-45d6-aa00-5ba8673639ce" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 65d861dffa594d914f0ed351254e851992632b28ab1d9b1e19810002bd8ecf93:/ /run/mco-extensions/os-extensions-content-1524627663" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1524627663" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-7d0e5b7f5b10497a44fe5df019367536 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 510e57e92984867b2685a2c973efabe9cd8f03e7482a805847b6adba220541f7:/ /run/mco-extensions/os-extensions-content-3172827521" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 510e57e92984867b2685a2c973efabe9cd8f03e7482a805847b6adba220541f7:/ /run/mco-extensions/os-extensions-content-3172827521" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-ef9b1497-1681-4845-b4e2-f3ba026aef3d quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 510e57e92984867b2685a2c973efabe9cd8f03e7482a805847b6adba220541f7:/ /run/mco-extensions/os-extensions-content-3172827521" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-ef9b1497-1681-4845-b4e2-f3ba026aef3d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-ef9b1497-1681-4845-b4e2-f3ba026aef3d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3172827521" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-71d614f9-55e7-477c-a14a-8f4aea09fbd4 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp ad3215cc82f24bf63322aa9e10b8e730a111bb28a821b59a4e226279933d099c:/ /run/mco-extensions/os-extensions-content-3849098164" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp ad3215cc82f24bf63322aa9e10b8e730a111bb28a821b59a4e226279933d099c:/ /run/mco-extensions/os-extensions-content-3849098164" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp ad3215cc82f24bf63322aa9e10b8e730a111bb28a821b59a4e226279933d099c:/ /run/mco-extensions/os-extensions-content-3849098164" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-71d614f9-55e7-477c-a14a-8f4aea09fbd4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-71d614f9-55e7-477c-a14a-8f4aea09fbd4" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3849098164" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-087a10bf-aad0-4847-b41e-4d27d22dabc7 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:4daf9b1718d51333cdd76673ee8510bae520602a9a76633068cc2190e28374b4" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 9e51eebe47f0696168a39416e6b8e55fcbf0cd49f2df014fde48b6a8e3c7c3f9:/ /run/mco-extensions/os-extensions-content-3047382224" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3047382224" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 9e51eebe47f0696168a39416e6b8e55fcbf0cd49f2df014fde48b6a8e3c7c3f9:/ /run/mco-extensions/os-extensions-content-3047382224" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-087a10bf-aad0-4847-b41e-4d27d22dabc7" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 9e51eebe47f0696168a39416e6b8e55fcbf0cd49f2df014fde48b6a8e3c7c3f9:/ /run/mco-extensions/os-extensions-content-3047382224" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-087a10bf-aad0-4847-b41e-4d27d22dabc7" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-802b0d5691480a4630b25e45ed0fea25 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:78409cd899d99de57fafd94176a2dfdd81749bf3bce2a20463767322a6957fe1" contains 7 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:d4ebb2e827b8b5ceadeaae544094c2b2b29c4e83b1413293ae24fa50e4a27db3" contains 17 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


10. Deployment: machine-config-daemon
  ID: a387006a-e0d4-46ec-ac89-2a3bb6ba15c9
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.01

  Risk Breakdown:

    * Policy Violations:
         Score: 1.78
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp d1af0baddb781a8be5d2577ebc857e93c54d3ebd9e69abfae5b0e0ae18cc497e:/ /run/mco-extensions/os-extensions-content-2541571972" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-d8762b65-5967-4e6e-b95b-d27335d14b88 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4235819874" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-d8762b65-5967-4e6e-b95b-d27335d14b88" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp b511f7d4e8eae42079920dabbc2b858cca1ea819714d71ad54ef241d2f85cf27:/ /run/mco-extensions/os-extensions-content-4235819874" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-d8762b65-5967-4e6e-b95b-d27335d14b88" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp b511f7d4e8eae42079920dabbc2b858cca1ea819714d71ad54ef241d2f85cf27:/ /run/mco-extensions/os-extensions-content-4235819874" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp b511f7d4e8eae42079920dabbc2b858cca1ea819714d71ad54ef241d2f85cf27:/ /run/mco-extensions/os-extensions-content-4235819874" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-7486d7ce-36c9-48b7-8b1f-a7fbdaccd4c2" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2541571972" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-7486d7ce-36c9-48b7-8b1f-a7fbdaccd4c2" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 8a053455fe808ed47d82708b12f315f3fb6e5fee3fbef67d40147cedec0abbf1:/ /run/mco-extensions/os-extensions-content-533120563" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-a82410a1-5628-4d43-be75-e48755fa44ad quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 06163162d13cb6c0170c251c7e2dda57f4cbbf5e3233cc82eea811734fde21db:/ /run/mco-extensions/os-extensions-content-293590761" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 06163162d13cb6c0170c251c7e2dda57f4cbbf5e3233cc82eea811734fde21db:/ /run/mco-extensions/os-extensions-content-293590761" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-7be2c39d-62ca-45b1-9074-f4269b1cbda0" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 06163162d13cb6c0170c251c7e2dda57f4cbbf5e3233cc82eea811734fde21db:/ /run/mco-extensions/os-extensions-content-293590761" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 8a053455fe808ed47d82708b12f315f3fb6e5fee3fbef67d40147cedec0abbf1:/ /run/mco-extensions/os-extensions-content-533120563" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-293590761" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-7be2c39d-62ca-45b1-9074-f4269b1cbda0" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-7be2c39d-62ca-45b1-9074-f4269b1cbda0 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-533120563" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 8a053455fe808ed47d82708b12f315f3fb6e5fee3fbef67d40147cedec0abbf1:/ /run/mco-extensions/os-extensions-content-533120563" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-a82410a1-5628-4d43-be75-e48755fa44ad" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-a82410a1-5628-4d43-be75-e48755fa44ad" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-edbc73ea63173bcfb4a72fe80ef0f5e1 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-5fe20a09-061c-40a3-86ea-150c1f99135b" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-5fe20a09-061c-40a3-86ea-150c1f99135b quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 5baaf394e2464c53fe21aff8f74d3b1ccbd70422a8efc59398b574d117bde599:/ /run/mco-extensions/os-extensions-content-1854069803" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 5baaf394e2464c53fe21aff8f74d3b1ccbd70422a8efc59398b574d117bde599:/ /run/mco-extensions/os-extensions-content-1854069803" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 5baaf394e2464c53fe21aff8f74d3b1ccbd70422a8efc59398b574d117bde599:/ /run/mco-extensions/os-extensions-content-1854069803" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1854069803" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-5fe20a09-061c-40a3-86ea-150c1f99135b" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-c15fb11e-614e-42ba-880d-371a0c347ded quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-c15fb11e-614e-42ba-880d-371a0c347ded" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 6d41a09dcda55ef6108c80b1b3147bb2d64b45f60e5b467afc99c1b8edc961e6:/ /run/mco-extensions/os-extensions-content-3357319856" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 74e466cfb2ccde1dc330d342309390acc36d17cc11f4ffd835b54a60b28782dd:/ /run/mco-extensions/os-extensions-content-1723624949" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-3db999f3-0578-4cd1-b209-0b56aea47d85 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 74e466cfb2ccde1dc330d342309390acc36d17cc11f4ffd835b54a60b28782dd:/ /run/mco-extensions/os-extensions-content-1723624949" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 74e466cfb2ccde1dc330d342309390acc36d17cc11f4ffd835b54a60b28782dd:/ /run/mco-extensions/os-extensions-content-1723624949" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-3db999f3-0578-4cd1-b209-0b56aea47d85" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1723624949" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-3db999f3-0578-4cd1-b209-0b56aea47d85" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp d1af0baddb781a8be5d2577ebc857e93c54d3ebd9e69abfae5b0e0ae18cc497e:/ /run/mco-extensions/os-extensions-content-2541571972" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-7486d7ce-36c9-48b7-8b1f-a7fbdaccd4c2 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp d1af0baddb781a8be5d2577ebc857e93c54d3ebd9e69abfae5b0e0ae18cc497e:/ /run/mco-extensions/os-extensions-content-2541571972" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-c15fb11e-614e-42ba-880d-371a0c347ded" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 6d41a09dcda55ef6108c80b1b3147bb2d64b45f60e5b467afc99c1b8edc961e6:/ /run/mco-extensions/os-extensions-content-3357319856" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 6d41a09dcda55ef6108c80b1b3147bb2d64b45f60e5b467afc99c1b8edc961e6:/ /run/mco-extensions/os-extensions-content-3357319856" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e80b9a04303a7ccc3caa7d2d1af8db5a19a985c3e42d2f9f08a45a873cae3609:/ /run/mco-extensions/os-extensions-content-3424264883" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3357319856" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e80b9a04303a7ccc3caa7d2d1af8db5a19a985c3e42d2f9f08a45a873cae3609:/ /run/mco-extensions/os-extensions-content-3424264883" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-0424ee4b-4e0c-46be-a037-57d0935074a3 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e80b9a04303a7ccc3caa7d2d1af8db5a19a985c3e42d2f9f08a45a873cae3609:/ /run/mco-extensions/os-extensions-content-3424264883" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-0424ee4b-4e0c-46be-a037-57d0935074a3" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-0424ee4b-4e0c-46be-a037-57d0935074a3" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3424264883" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-4ed201ea-55df-4faf-b43a-182a077367dc" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-4ed201ea-55df-4faf-b43a-182a077367dc quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-e9ab50a2-376c-49d6-b33d-4c6cfc60a7a7 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 236f2dbbba540298036c0134754e3892d39261f8f36c6d6480513bf44c163631:/ /run/mco-extensions/os-extensions-content-1571326500" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 236f2dbbba540298036c0134754e3892d39261f8f36c6d6480513bf44c163631:/ /run/mco-extensions/os-extensions-content-1571326500" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 236f2dbbba540298036c0134754e3892d39261f8f36c6d6480513bf44c163631:/ /run/mco-extensions/os-extensions-content-1571326500" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1571326500" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 94f0b48b908c47c5afb5c9e5c5e5236631c65cf2bd5b46b8acead2537d9ec1ec:/ /run/mco-extensions/os-extensions-content-323043727" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-e9ab50a2-376c-49d6-b33d-4c6cfc60a7a7" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 94f0b48b908c47c5afb5c9e5c5e5236631c65cf2bd5b46b8acead2537d9ec1ec:/ /run/mco-extensions/os-extensions-content-323043727" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-e9ab50a2-376c-49d6-b33d-4c6cfc60a7a7" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-323043727" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 94f0b48b908c47c5afb5c9e5c5e5236631c65cf2bd5b46b8acead2537d9ec1ec:/ /run/mco-extensions/os-extensions-content-323043727" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-4ed201ea-55df-4faf-b43a-182a077367dc" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-752c371d-f18d-40c3-8088-ebe4447a0b53 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp d200ccf349beb5850e28b21bcd2345fc53f0fd7cf389a1b6d084f93698ccdbf7:/ /run/mco-extensions/os-extensions-content-4041558141" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-752c371d-f18d-40c3-8088-ebe4447a0b53" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4041558141" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp d200ccf349beb5850e28b21bcd2345fc53f0fd7cf389a1b6d084f93698ccdbf7:/ /run/mco-extensions/os-extensions-content-4041558141" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-752c371d-f18d-40c3-8088-ebe4447a0b53" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp d200ccf349beb5850e28b21bcd2345fc53f0fd7cf389a1b6d084f93698ccdbf7:/ /run/mco-extensions/os-extensions-content-4041558141" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-edbc73ea63173bcfb4a72fe80ef0f5e1 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4177764160" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-f6948fc1-4a50-4ab5-9a34-d1ab7fea9cbc quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 714787f7d2b06087f856713640087838b7fd9357b94fb3f8d2babbf4bb94a1fa:/ /run/mco-extensions/os-extensions-content-4177764160" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 714787f7d2b06087f856713640087838b7fd9357b94fb3f8d2babbf4bb94a1fa:/ /run/mco-extensions/os-extensions-content-4177764160" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-f6948fc1-4a50-4ab5-9a34-d1ab7fea9cbc" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-f6948fc1-4a50-4ab5-9a34-d1ab7fea9cbc" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 714787f7d2b06087f856713640087838b7fd9357b94fb3f8d2babbf4bb94a1fa:/ /run/mco-extensions/os-extensions-content-4177764160" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-5d2cef78-ed9a-45a1-ab0f-1b2cf2e5cbea quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 22044b9abd53e92677b2156307504d19a040301f5c9638a3bf14357b447b229b:/ /run/mco-extensions/os-extensions-content-2658515139" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-5d2cef78-ed9a-45a1-ab0f-1b2cf2e5cbea" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-5d2cef78-ed9a-45a1-ab0f-1b2cf2e5cbea" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2658515139" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 22044b9abd53e92677b2156307504d19a040301f5c9638a3bf14357b447b229b:/ /run/mco-extensions/os-extensions-content-2658515139" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 22044b9abd53e92677b2156307504d19a040301f5c9638a3bf14357b447b229b:/ /run/mco-extensions/os-extensions-content-2658515139" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-2873ab53-f921-4c33-983e-b70335869728 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp e4d710bf4a8fe9d1ab6814d7f08ab652e45837af95be3e4fb215a73b625ffd7f:/ /run/mco-extensions/os-extensions-content-582358597" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp e4d710bf4a8fe9d1ab6814d7f08ab652e45837af95be3e4fb215a73b625ffd7f:/ /run/mco-extensions/os-extensions-content-582358597" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp e4d710bf4a8fe9d1ab6814d7f08ab652e45837af95be3e4fb215a73b625ffd7f:/ /run/mco-extensions/os-extensions-content-582358597" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-582358597" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-2873ab53-f921-4c33-983e-b70335869728" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-2873ab53-f921-4c33-983e-b70335869728" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-05a9b9de074a84fcaf5ef2fc45ed53e7 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/registries.conf /etc/machine-config-daemon/orig/etc/containers/registries.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/policy.json /etc/machine-config-daemon/orig/etc/containers/policy.json.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "cp" with args "-a --reflink=auto /etc/containers/storage.conf /etc/machine-config-daemon/orig/etc/containers/storage.conf.mcdorig" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:6a962ad9b7608d63e6eae9caf5a289cb09c06828d81bb610368d7b137860a740" contains 13 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:28a5aeb02ec9a11295610d314aa70f441d51d9326d3e9840843375dd5292305a" contains 23 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


11. Deployment: machine-config-daemon
  ID: 300da0fb-66ae-4778-a75c-9222a4024127
  Namespace: openshift-machine-config-operator
  Cluster: 
  Risk Score: 8.01

  Risk Breakdown:

    * Policy Violations:
         Score: 1.78
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 25dc630fc7492ec0f28b01200305dc3de055dacb14ff46e5e738d9ca33a8c80c:/ /run/mco-extensions/os-extensions-content-3241658621" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 25dc630fc7492ec0f28b01200305dc3de055dacb14ff46e5e738d9ca33a8c80c:/ /run/mco-extensions/os-extensions-content-3241658621" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-2af257ac-6801-4576-b693-586f902baa2e quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 25dc630fc7492ec0f28b01200305dc3de055dacb14ff46e5e738d9ca33a8c80c:/ /run/mco-extensions/os-extensions-content-3241658621" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-2af257ac-6801-4576-b693-586f902baa2e" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-2af257ac-6801-4576-b693-586f902baa2e" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3241658621" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 053b8a2a4f637353636ea4d4f528d12426ee347682970f5583663b440887d200:/ /run/mco-extensions/os-extensions-content-1443903918" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1443903918" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 053b8a2a4f637353636ea4d4f528d12426ee347682970f5583663b440887d200:/ /run/mco-extensions/os-extensions-content-1443903918" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-e9bc563f-ee49-4693-bd70-a79ef2fa007b" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-e9bc563f-ee49-4693-bd70-a79ef2fa007b" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-772e89907ac0e2a02dda145d20208659 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-e9bc563f-ee49-4693-bd70-a79ef2fa007b quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 053b8a2a4f637353636ea4d4f528d12426ee347682970f5583663b440887d200:/ /run/mco-extensions/os-extensions-content-1443903918" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2996509293" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 084a23a32fe89e0c350eba6f2ff7274d715bff6245021c611d09ae45c71076df:/ /run/mco-extensions/os-extensions-content-2127413163" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 084a23a32fe89e0c350eba6f2ff7274d715bff6245021c611d09ae45c71076df:/ /run/mco-extensions/os-extensions-content-2127413163" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-08db6f30-c0bc-4c1c-8338-f40a811f191c quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 084a23a32fe89e0c350eba6f2ff7274d715bff6245021c611d09ae45c71076df:/ /run/mco-extensions/os-extensions-content-2127413163" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-08db6f30-c0bc-4c1c-8338-f40a811f191c" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2127413163" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-08db6f30-c0bc-4c1c-8338-f40a811f191c" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 4214edeb14dcbe68a159d5643a8c88cfe5371362c45439922000d726a72508fc:/ /run/mco-extensions/os-extensions-content-3882488688" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-3257962b-b1f4-46be-83b9-a33d10d39d2f quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 4214edeb14dcbe68a159d5643a8c88cfe5371362c45439922000d726a72508fc:/ /run/mco-extensions/os-extensions-content-3882488688" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 4214edeb14dcbe68a159d5643a8c88cfe5371362c45439922000d726a72508fc:/ /run/mco-extensions/os-extensions-content-3882488688" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-3257962b-b1f4-46be-83b9-a33d10d39d2f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-3257962b-b1f4-46be-83b9-a33d10d39d2f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3882488688" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 98d53e73a218663504e2846afe9236969c65e6d386a0e180705ef5911c685cc6:/ /run/mco-extensions/os-extensions-content-3350571612" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-8318d81d-7bf3-4961-9b7a-8ae5469cb8e7 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 98d53e73a218663504e2846afe9236969c65e6d386a0e180705ef5911c685cc6:/ /run/mco-extensions/os-extensions-content-3350571612" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 98d53e73a218663504e2846afe9236969c65e6d386a0e180705ef5911c685cc6:/ /run/mco-extensions/os-extensions-content-3350571612" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3350571612" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-8318d81d-7bf3-4961-9b7a-8ae5469cb8e7" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-8318d81d-7bf3-4961-9b7a-8ae5469cb8e7" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-772e89907ac0e2a02dda145d20208659 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp ab456eaea4932dd2564530e4fbcc08b175987e3b88cca5e8a62164fefadf463a:/ /run/mco-extensions/os-extensions-content-1190441937" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp ab456eaea4932dd2564530e4fbcc08b175987e3b88cca5e8a62164fefadf463a:/ /run/mco-extensions/os-extensions-content-1190441937" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp ab456eaea4932dd2564530e4fbcc08b175987e3b88cca5e8a62164fefadf463a:/ /run/mco-extensions/os-extensions-content-1190441937" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-84f0138d-a2a0-47f6-9b59-3e6ceade86cc quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-1190441937" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-84f0138d-a2a0-47f6-9b59-3e6ceade86cc" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-84f0138d-a2a0-47f6-9b59-3e6ceade86cc" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-18435735-3199-4ba4-87f7-8c8355607e8b quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-18435735-3199-4ba4-87f7-8c8355607e8b" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp be8fffe6c10469a86e930117c38f210bfe7203a8f7c64681ba43085e6cde9c48:/ /run/mco-extensions/os-extensions-content-2996509293" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-18435735-3199-4ba4-87f7-8c8355607e8b" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp be8fffe6c10469a86e930117c38f210bfe7203a8f7c64681ba43085e6cde9c48:/ /run/mco-extensions/os-extensions-content-2996509293" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp be8fffe6c10469a86e930117c38f210bfe7203a8f7c64681ba43085e6cde9c48:/ /run/mco-extensions/os-extensions-content-2996509293" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp f205cdb805584e9f5ce161e23b08a0dc09486a8cc52163686be2e9484878a1ac:/ /run/mco-extensions/os-extensions-content-177479404" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-e9390f08-351a-461a-a8a4-344738c90e31 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp f205cdb805584e9f5ce161e23b08a0dc09486a8cc52163686be2e9484878a1ac:/ /run/mco-extensions/os-extensions-content-177479404" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp f205cdb805584e9f5ce161e23b08a0dc09486a8cc52163686be2e9484878a1ac:/ /run/mco-extensions/os-extensions-content-177479404" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 1266ef368947fda8679955542f5d508d7a7903ef4b20b32bc6d127912d8b4de8:/ /run/mco-extensions/os-extensions-content-4032789165" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 1266ef368947fda8679955542f5d508d7a7903ef4b20b32bc6d127912d8b4de8:/ /run/mco-extensions/os-extensions-content-4032789165" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-ebaffa87-2763-4eab-b2f5-fd9e716797ef quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 1266ef368947fda8679955542f5d508d7a7903ef4b20b32bc6d127912d8b4de8:/ /run/mco-extensions/os-extensions-content-4032789165" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-ebaffa87-2763-4eab-b2f5-fd9e716797ef" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-ebaffa87-2763-4eab-b2f5-fd9e716797ef" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-4032789165" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/tmpfiles.d/cleanup-cni.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-739486974" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 0f590332e565c883e6d62519c2fe8810736c38df6663c08b972d695a4ff1d8ff:/ /run/mco-extensions/os-extensions-content-739486974" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-5b04fe61-6f14-4d05-aefc-86266d824604" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 0f590332e565c883e6d62519c2fe8810736c38df6663c08b972d695a4ff1d8ff:/ /run/mco-extensions/os-extensions-content-739486974" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-5b04fe61-6f14-4d05-aefc-86266d824604 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 0f590332e565c883e6d62519c2fe8810736c38df6663c08b972d695a4ff1d8ff:/ /run/mco-extensions/os-extensions-content-739486974" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-5b04fe61-6f14-4d05-aefc-86266d824604" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-2597069037" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp cec53a04031a60fc55db9ec68110bd7c63f6483faab1db987ad1a66cb8e9e9a1:/ /run/mco-extensions/os-extensions-content-2597069037" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-9cf5edbb-3cdf-487f-b867-6c70d9392e80 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp cec53a04031a60fc55db9ec68110bd7c63f6483faab1db987ad1a66cb8e9e9a1:/ /run/mco-extensions/os-extensions-content-2597069037" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-master-772e89907ac0e2a02dda145d20208659 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp cec53a04031a60fc55db9ec68110bd7c63f6483faab1db987ad1a66cb8e9e9a1:/ /run/mco-extensions/os-extensions-content-2597069037" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-9cf5edbb-3cdf-487f-b867-6c70d9392e80" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-9cf5edbb-3cdf-487f-b867-6c70d9392e80" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-e9390f08-351a-461a-a8a4-344738c90e31" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-177479404" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-e9390f08-351a-461a-a8a4-344738c90e31" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/credential-providers/ecr-credential-provider.yaml" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/01-ctrcfg-defaultRuntime" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/20-keyfiles.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/01-ipv6.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nm-clean-initrd-state.sh" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/conf.d/sdn.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/crio/crio.conf.d/00-default" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/ca.crt" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/cloud.conf" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-gcp-disable-idpf-tx-checksum-off" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/apiserver-url.env" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/audit/rules.d/mco-audit-quiet-containers.rules" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/kubernetes/kubelet-plugins/volume/exec/.dummy" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/NetworkManager/dispatcher.d/99-esp-offload" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /etc/pki/ca-trust/source/anchors/openshift-config-user-ca-bundle.crt" in container machine-config-daemon
           - Detected execution of suspicious process "usermod" with args "-p * core" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "pigz" with args "-d" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 65a73b12b0753b084f16b40f54a55a5d423608b6ca067b9941a5de7cedd15fec:/ /run/mco-extensions/os-extensions-content-3268684289" in container machine-config-daemon
           - Detected execution of suspicious process "rpm" with args "-qf /usr/local/bin/nmstate-configuration.sh" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "images -q --filter reference=quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "pull -q --authfile /var/lib/kubelet/config.json quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 65a73b12b0753b084f16b40f54a55a5d423608b6ca067b9941a5de7cedd15fec:/ /run/mco-extensions/os-extensions-content-3268684289" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 65a73b12b0753b084f16b40f54a55a5d423608b6ca067b9941a5de7cedd15fec:/ /run/mco-extensions/os-extensions-content-3268684289" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-ad46a603-1a95-483a-810e-d93258867bc7 quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-ad46a603-1a95-483a-810e-d93258867bc7" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-ad46a603-1a95-483a-810e-d93258867bc7" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-3268684289" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "create --net=none --annotation=org.openshift.machineconfigoperator.pivot=true --name ostree-container-pivot-cc94a6e9-ee1e-43e0-8003-98343795ba9d quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:9c968ab0c261bef17cb8dc2cd0f630b53e11022ae631f2d5a2188c0250ed549f" in container machine-config-daemon
           - Detected execution of suspicious process "nice" with args "-- ionice -c 3 podman cp 5b3c5a101f3e7d8246f3daf419fd7771ba6c7024d1d13cf275920c13b09a1064:/ /run/mco-extensions/os-extensions-content-510576870" in container machine-config-daemon
           - Detected execution of suspicious process "ionice" with args "-c 3 podman cp 5b3c5a101f3e7d8246f3daf419fd7771ba6c7024d1d13cf275920c13b09a1064:/ /run/mco-extensions/os-extensions-content-510576870" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "cp 5b3c5a101f3e7d8246f3daf419fd7771ba6c7024d1d13cf275920c13b09a1064:/ /run/mco-extensions/os-extensions-content-510576870" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "rm -f ostree-container-pivot-cc94a6e9-ee1e-43e0-8003-98343795ba9d" in container machine-config-daemon
           - Detected execution of suspicious process "chcon" with args "-R -t var_run_t /run/mco-extensions/os-extensions-content-510576870" in container machine-config-daemon
           - Detected execution of suspicious process "podman" with args "kill ostree-container-pivot-cc94a6e9-ee1e-43e0-8003-98343795ba9d" in container machine-config-daemon
           - Detected execution of suspicious process "systemd-run" with args "--unit machine-config-daemon-reboot --description machine-config-daemon: Node will reboot into config rendered-worker-2fab3d8824841ffc050a405fc158ce89 -p Requires=ostree-finalize-staged.service -p After=ostree-finalize-staged.service /bin/sh -c systemctl reboot" in container machine-config-daemon

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:6a962ad9b7608d63e6eae9caf5a289cb09c06828d81bb610368d7b137860a740" contains 13 CVEs with severities ranging between Moderate and Critical
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:28a5aeb02ec9a11295610d314aa70f441d51d9326d3e9840843375dd5292305a" contains 23 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


12. Deployment: node-ca
  ID: e313fd56-0b62-403c-a385-a5e363746936
  Namespace: openshift-image-registry
  Cluster: 
  Risk Score: 8.01

  Risk Breakdown:

    * Policy Violations:
         Score: 1.78
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "kill" with args "341927" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "kill" with args "342199" in container node-ca
           - Detected execution of suspicious process "kill" with args "342029" in container node-ca
           - Detected execution of suspicious process "kill" with args "341723" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "kill" with args "341978" in container node-ca
           - Detected execution of suspicious process "kill" with args "341774" in container node-ca
           - Detected execution of suspicious process "kill" with args "341927" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "kill" with args "342233" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "kill" with args "341825" in container node-ca
           - Detected execution of suspicious process "kill" with args "342165" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "kill" with args "342097" in container node-ca
           - Detected execution of suspicious process "kill" with args "342130" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "kill" with args "342215" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:eed22a92785483c0a4ad81813b61f8ddddc0cd4ddc37314d3a4673615040d441" contains 17 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


13. Deployment: aws-ebs-csi-driver-node
  ID: 3c62d2b4-b188-4b7c-9540-64ae472769d6
  Namespace: openshift-cluster-csi-drivers
  Cluster: 
  Risk Score: 8.01

  Risk Breakdown:

    * Policy Violations:
         Score: 1.78
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "sh" with args "-c rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar
           - Detected execution of suspicious process "rm" with args "--coreutils-prog-shebang=rm /usr/bin/rm -rf /registration/ebs.csi.aws.com-reg.sock /csi/csi.sock" in container csi-node-driver-registrar

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:ed32a31dcdd426e65bdfdcaa49d8522b6d6fd3397a7598ebdb2a5a10eed2f10e" contains 11 CVEs with severities ranging between Low and Important
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:2f2d82d8d0e5f17be5ec0e6c2b8dba0cafef0a34916a6058c0e72d2b3d8180d7" contains 3 CVEs with severities ranging between Moderate and Moderate
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:3578a192c093c8262f3f8546f7e87f5a3af45d1ec7879ee75e35e164e018e0c0" contains 3 CVEs with severities ranging between Moderate and Moderate

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


14. Deployment: splunkforwarder-ds
  ID: ec311491-431d-407f-9b1d-9d05e8790fac
  Namespace: openshift-security
  Cluster: 
  Risk Score: 5.85

  Risk Breakdown:

    * Policy Violations:
         Score: 1.30
         Max Weight: 4.00
         Contributing Factors:
           - Container with privilege escalation allowed (severity: Medium)
           - systemctl Execution (except --version) (severity: Low)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf
           - Detected execution of suspicious process "tail" with args "--coreutils-prog-shebang=tail /usr/bin/tail -F /opt/splunkforwarder/var/log/splunk/splunkd.log" in container splunk-uf

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/app-sre/splunk-forwarder@sha256:2c2a88bb54a51e2fd452faa3fa06c1464406aa185cab7d5dc20f8e61bb68f017" contains 40 CVEs with severities ranging between Low and Moderate

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


15. Deployment: node-resolver
  ID: 27ecdee8-ab7e-4be5-992e-6c1cf0a581fd
  Namespace: openshift-dns
  Cluster: 
  Risk Score: 5.59

  Risk Breakdown:

    * Policy Violations:
         Score: 2.32
         Max Weight: 4.00
         Contributing Factors:
           - Fixable Critical Severity in non-`rhacs-` namespaces on Prod (severity: High)
           - Privileged Containers with Important and Critical Fixable CVEs (Infra) (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 2.14
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "kill" with args "147" in container dns-node-resolver
           - Detected execution of suspicious process "kill" with args "307" in container dns-node-resolver

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "image-registry.openshift-image-registry.svc:5000/openshift/cli:latest" contains 20 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


16. Deployment: node-resolver
  ID: 69ecf137-f7cf-4dac-a27a-3827b2b86b68
  Namespace: openshift-dns
  Cluster: 
  Risk Score: 5.59

  Risk Breakdown:

    * Policy Violations:
         Score: 2.32
         Max Weight: 4.00
         Contributing Factors:
           - Fixable Critical Severity in non-`rhacs-` namespaces on Prod (severity: High)
           - Privileged Containers with Important and Critical Fixable CVEs (Infra) (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 2.14
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "kill" with args "551" in container dns-node-resolver
           - Detected execution of suspicious process "kill" with args "417" in container dns-node-resolver

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "image-registry.openshift-image-registry.svc:5000/openshift/cli:latest" contains 20 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


17. Deployment: scanner
  ID: c88747c0-60e0-497f-b63c-8b7d86ca788d
  Namespace: rhacs-crrsgk313038bqib3mb0
  Cluster: 
  Risk Score: 5.58

  Risk Breakdown:

    * Policy Violations:
         Score: 1.24
         Max Weight: 4.00
         Contributing Factors:
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm1233038033 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm3993560988 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3993560988 --query --all --queryformat %{name}\\n%{evr}\\n%{ARCH}\\n%{RPMTAG_MODULARITYLABEL}\\n[%{FILENAMES}\\n].\\n" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm1172887728 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3953919699 --query --whatprovides /usr/lib/python3.9/site-packages/idna-2.10-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3953919699 --query --whatprovides /usr/lib/python3.9/site-packages/iniparse-0.4-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm2486786506 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm1172887728 --query --all --queryformat %{name}\\n%{evr}\\n%{ARCH}\\n%{RPMTAG_MODULARITYLABEL}\\n[%{FILENAMES}\\n].\\n" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm3668125788 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3668125788 --query --whatprovides /usr/lib/python3.9/site-packages/urllib3-1.26.5-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm2486786506 --query --all --queryformat %{name}\\n%{evr}\\n%{ARCH}\\n%{RPMTAG_MODULARITYLABEL}\\n[%{FILENAMES}\\n].\\n" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm1233038033 --query --all --queryformat %{name}\\n%{evr}\\n%{ARCH}\\n%{RPMTAG_MODULARITYLABEL}\\n[%{FILENAMES}\\n].\\n" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3953919699 --query --whatprovides /usr/lib/python3.9/site-packages/PySocks-1.7.1-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3953919699 --query --whatprovides /usr/lib/python3.9/site-packages/decorator-4.4.2-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3668125788 --query --whatprovides /usr/lib/python3.9/site-packages/setuptools-53.0.0.dist-info/METADATA" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm3953919699 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3953919699 --query --whatprovides /usr/lib/python3.9/site-packages/chardet-4.0.0.dist-info/METADATA" in container scanner

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "registry.redhat.io/advanced-cluster-security/rhacs-scanner-rhel8:4.8.4" contains 101 CVEs with severities ranging between Low and Moderate

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


18. Deployment: scanner
  ID: dfd714ae-f286-4756-bbe4-4ddc02d88709
  Namespace: rhacs-d2ipfu24pk3c73cubi6g
  Cluster: 
  Risk Score: 5.58

  Risk Breakdown:

    * Policy Violations:
         Score: 1.24
         Max Weight: 4.00
         Contributing Factors:
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 4.00
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm2861957373 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm2861957373 --query --whatprovides /usr/lib/python3.9/site-packages/chardet-4.0.0.dist-info/METADATA" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm1988734472 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3281558199 --query --whatprovides /usr/lib/python3.9/site-packages/setuptools-53.0.0.dist-info/METADATA" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3281558199 --query --whatprovides /usr/lib64/python3.9/site-packages/subscription_manager-1.29.40.1-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm394979590 --query --all --queryformat %{name}\\n%{evr}\\n%{ARCH}\\n%{RPMTAG_MODULARITYLABEL}\\n[%{FILENAMES}\\n].\\n" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm2861957373 --query --whatprovides /usr/lib/python3.9/site-packages/decorator-4.4.2-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm2861957373 --query --whatprovides /usr/lib/python3.9/site-packages/idna-2.10-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm4187351118 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm4187351118 --query --all --queryformat %{name}\\n%{evr}\\n%{ARCH}\\n%{RPMTAG_MODULARITYLABEL}\\n[%{FILENAMES}\\n].\\n" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm3281558199 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpmdb" with args "--dbpath /tmp/rpm394979590 --rebuilddb" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm1988734472 --query --all --queryformat %{name}\\n%{evr}\\n%{ARCH}\\n%{RPMTAG_MODULARITYLABEL}\\n[%{FILENAMES}\\n].\\n" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm3281558199 --query --whatprovides /usr/lib/python3.9/site-packages/urllib3-1.26.5-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm2861957373 --query --whatprovides /usr/lib/python3.9/site-packages/PySocks-1.7.1-py3.9.egg-info/PKG-INFO" in container scanner
           - Detected execution of suspicious process "rpm" with args "--dbpath /tmp/rpm2861957373 --query --whatprovides /usr/lib/python3.9/site-packages/iniparse-0.4-py3.9.egg-info/PKG-INFO" in container scanner

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "registry.redhat.io/advanced-cluster-security/rhacs-scanner-rhel8:4.8.4" contains 101 CVEs with severities ranging between Low and Moderate

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


19. Deployment: central
  ID: e3923ac9-ef49-46e3-81d5-335f37019977
  Namespace: rhacs-cia0k15dhps1ojkmtme0
  Cluster: 
  Risk Score: 5.32

  Risk Breakdown:

    * Policy Violations:
         Score: 1.24
         Max Weight: 4.00
         Contributing Factors:
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 3.81
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "cat" with args "--coreutils-prog-shebang=cat /usr/bin/cat /run/secrets/stackrox.io/db-password/password" in container central
           - Detected execution of suspicious process "psql" with args "-h rhacs-cia0k15dhps1ojkmtme0-db-cluster.cluster-cptb0am6ojpr.us-east-1.rds.amazonaws.com -p 5432 -U rhacs_central -d central_active" in container central
           - Detected execution of suspicious process "sh" with args "-c more" in container central
           - Detected execution of suspicious process "sh" in container central
           - Detected execution of suspicious process "cat" with args "--coreutils-prog-shebang=cat /usr/bin/cat /var/run/secrets/stackrox.io/db-password/password" in container central
           - Detected execution of suspicious process "psql" with args "-h rhacs-cia0k15dhps1ojkmtme0-db-cluster.cluster-cptb0am6ojpr.us-east-1.rds.amazonaws.com -U rhacs_central -d central_active" in container central

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "registry.redhat.io/advanced-cluster-security/rhacs-main-rhel8:4.9.0" contains 97 CVEs with severities ranging between Low and Moderate

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


20. Deployment: node-ca
  ID: 55f6fda9-8355-4f45-a45f-82d1d6176a83
  Namespace: openshift-image-registry
  Cluster: 
  Risk Score: 5.26

  Risk Breakdown:

    * Policy Violations:
         Score: 1.78
         Max Weight: 4.00
         Contributing Factors:
           - Privileged Containers with Important and Critical Fixable CVEs (severity: High)
           - Container with privilege escalation allowed (severity: Medium)

    * Suspicious Process Executions:
         Score: 2.63
         Max Weight: 4.00
         Contributing Factors:
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "xargs" with args "-r kill" in container node-ca
           - Detected execution of suspicious process "mkdir" with args "--coreutils-prog-shebang=mkdir /usr/bin/mkdir /etc/docker/certs.d/image-registry.openshift-image-registry.svc.cluster.local:5000" in container node-ca

    * Image Vulnerabilities:
         Score: 1.00
         Max Weight: 4.00
         Contributing Factors:
           - Image "quay.io/openshift-release-dev/ocp-v4.0-art-dev@sha256:704d1e57d8d26a14f15b3624fe36400698ffd947e427fe487b69f89159615e3c" contains 33 CVEs with severities ranging between Low and Critical

    * Service Configuration:
         Score: 1.12
         Max Weight: 2.00
         Contributing Factors:
           - No capabilities were dropped


