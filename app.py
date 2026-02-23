#!/usr/bin/env python3
import os
import subprocess
import pwd
import sys

# Marking scheme
MARKS = {
    "git": 10,
    "nginx": 20,
    "website_file": 20,
    "ownership": 10,
    "python3": 10,
    "curl": 10,
    "vim": 10,
    "python_app": 10,
    "web_content": 10
}
total_score = 0

def add_marks(step, points):
    global total_score
    total_score += points
    print(f"✅ +{points} marks — {step}")

def fail_step(step):
    print(f"❌ {step}")

def check_command(cmd, description):
    result = subprocess.run(f"which {cmd}", shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        add_marks(description, MARKS.get(description, 0))
    else:
        fail_step(f"{description} is NOT installed")

def check_nginx():
    print("\n🔹 Checking Nginx...")
    try:
        result = subprocess.run("service nginx status", shell=True, capture_output=True, text=True)
        if "active" in result.stdout or "running" in result.stdout:
            add_marks("nginx", MARKS.get("nginx",0))
        else:
            fail_step("Nginx service is NOT running")
    except Exception as e:
        fail_step(f"Error checking Nginx: {e}")

def check_website_file():
    print("\n🔹 Checking website deployment...")
    path = "/var/www/html/index.html"
    if os.path.exists(path):
        add_marks("website_file", MARKS.get("website_file",0))
    else:
        fail_step("/var/www/html/index.html does NOT exist")

def check_ownership():
    print("\n🔹 Checking /var/www/html ownership...")
    uid = os.stat("/var/www/html").st_uid
    owner = pwd.getpwuid(uid).pw_name
    if owner == "root":
        fail_step("/var/www/html/ ownership is wrong")
    else:
        add_marks("ownership", MARKS.get("ownership",0))
        print(f"✅ Ownership is {owner} → Correct (non-root)")

def check_python_app():
    print("\n🔹 Checking Python application...")
    app_path = "/data/app.py"
    if os.path.exists(app_path):
        add_marks("python_app", MARKS.get("python_app",0))
    else:
        fail_step("/data/app.py does NOT exist")

def check_web_content():
    print("\n🔹 Checking localhost content for 'Y-Technologies' keyword...")
    try:
        result = subprocess.run("curl -s http://localhost", shell=True, capture_output=True, text=True)
        output = result.stdout
        if "Y-Technologies" in output:
            add_marks("web_content", MARKS.get("web_content",0))
        else:
            fail_step("Keyword 'Y-Technologies' NOT found in localhost page")
    except Exception as e:
        fail_step(f"Error checking web content: {e}")

def main():
    print("\n==============================")
    print("🧪 Starting Lab Validation")
    print("==============================")
    
    # Check commands
    check_command("git", "git")
    check_command("python3", "python3")
    check_command("curl", "curl")
    check_command("vim", "vim")
    
    # Nginx
    check_nginx()
    
    # Website file
    check_website_file()
    
    # Ownership
    check_ownership()
    
    # Python app
    check_python_app()
    
    # Web content
    check_web_content()
    
    print("\n==============================")
    print(f"🎯 TOTAL SCORE: {total_score} / {sum(MARKS.values())}")
    if total_score >= 60:
        print("🏆 RESULT: PASS")
    else:
        print("🚫 RESULT: FAIL")
    print("==============================")

if __name__ == "__main__":
    main()
