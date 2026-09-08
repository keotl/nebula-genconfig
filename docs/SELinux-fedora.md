# SELinux setup when deploying to fedora (atomic)

```
~
# 1. Disable dontaudit rules so all denials are logged
semodule -DB

# 2. Try to start nebula (it will fail, that's fine)
systemctl restart nebula

# 3. Capture the denials and generate a policy module
ausearch -m avc --raw | audit2allow -M nebula-local

# 4. Re-enable dontaudit rules
semodule -B

# 5. Load the policy module
semodule -i nebula-local.pp

# 6. Start nebula
systemctl restart nebula
```
