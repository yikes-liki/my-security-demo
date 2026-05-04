cat > app.py << 'EOF'
import requests  # Old vulnerable version

password = "secret123"  # Hardcoded secret

print("Starting app...")
EOF