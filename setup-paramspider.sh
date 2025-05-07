#!/bin/bash

# === Settings ===
INSTALL_DIR=~/Tools/ParamSpider
BIN_LINK=/usr/local/bin/paramspider

echo "[+] Cloning ParamSpider..."
git clone https://github.com/0xKayala/ParamSpider "$INSTALL_DIR"

echo "[+] Creating virtual environment..."
python3 -m venv "$INSTALL_DIR/venv"

echo "[+] Activating venv and installing dependencies..."
source "$INSTALL_DIR/venv/bin/activate"

# Install + fix dependencies
pip install six
pip install 'urllib3>=1.26.6,<2.0.0' --upgrade
pip install -r "$INSTALL_DIR/requirements.txt"
pip install 'requests>=2.25.1' --upgrade

deactivate

echo "[+] Creating wrapper script to call ParamSpider inside venv..."
WRAPPER="$INSTALL_DIR/run-paramspider.sh"
cat <<EOF > "$WRAPPER"
#!/bin/bash
source "$INSTALL_DIR/venv/bin/activate"
python3 "$INSTALL_DIR/paramspider.py" "\$@"
EOF

chmod +x "$WRAPPER"

echo "[+] Symlinking to $BIN_LINK..."
sudo ln -sf "$WRAPPER" "$BIN_LINK"

echo "[✅] Install complete! Sekarang lo bisa jalanin kayak gini:"
echo ""
echo "     paramspider -d example.com"
echo ""
