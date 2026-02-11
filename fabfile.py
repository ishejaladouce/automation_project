from invoke import run

# Step 1: Install MySQL server
def install_mysql():
    print("Installing MySQL...")
    run("sudo apt update -y", pty=True)
    run("sudo apt install mysql-server -y", pty=True)

# Step 2: Create database
def create_database():
    print("Creating database...")
    run('sudo mysql -e "CREATE DATABASE IF NOT EXISTS automation_db;"', pty=True)

# Step 3: Load SQL dump
def load_sql_dump():
    print("Loading SQL dump...")
    run("sudo mysql automation_db < dump.sql", pty=True)

# Main function to run all steps
def main():
    install_mysql()
    create_database()
    load_sql_dump()
    print("Automation completed successfully!")

# Run main if this file is executed
if __name__ == "__main__":
    main()
