import pymysql

def create_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Anilinternship@8",
        port=5000
    )

def setup_database():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS hospital_db")
    cursor.execute("USE hospital_db")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            patient_id INT PRIMARY KEY AUTO_INCREMENT,
            name VARCHAR(50),
            age INT,
            gender VARCHAR(10),
            disease VARCHAR(100)
        )
    """)

    conn.commit()
    conn.close()

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Anilinternship@8",
        database="hospital_db",
        port=5000
    )

def add_patient():
    conn = get_db_connection()
    cursor = conn.cursor()

    name = input("Enter patient name: ")
    age = int(input("Enter age: "))
    gender = input("Enter gender: ")
    disease = input("Enter disease: ")

    cursor.execute(
        "INSERT INTO patients (name, age, gender, disease) VALUES (%s, %s, %s, %s)",
        (name, age, gender, disease)
    )

    conn.commit()
    conn.close()
    print("✅ Patient added successfully!\n")

def view_patients():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()

    print("\n--- Patient Records ---")
    for row in rows:
        print(row)

    conn.close()

def update_patient():
    conn = get_db_connection()
    cursor = conn.cursor()

    patient_id = int(input("Enter patient ID to update: "))
    new_disease = input("Enter new disease: ")

    cursor.execute(
        "UPDATE patients SET disease = %s WHERE patient_id = %s",
        (new_disease, patient_id)
    )

    conn.commit()
    conn.close()
    print("✅ Patient updated successfully!\n")

def delete_patient():
    conn = get_db_connection()
    cursor = conn.cursor()

    patient_id = int(input("Enter patient ID to delete: "))

    cursor.execute(
        "DELETE FROM patients WHERE patient_id = %s",
        (patient_id,)
    )

    conn.commit()
    conn.close()
    print("✅ Patient deleted successfully!\n")

# Main Program
setup_database()

while True:
    print("===== Hospital Management System =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Update Patient")
    print("4. Delete Patient")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        update_patient()
    elif choice == "4":
        delete_patient()
    elif choice == "5":
        print("Exiting system...")
        break
    else:
        print("Invalid choice!\n")
        