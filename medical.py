medical_dictionary = {

    "icu":
    "ICU (Intensive Care Unit) is a specialized hospital department where critically ill patients receive continuous monitoring and advanced medical care.",

    "opd":
    "OPD (Outpatient Department) is the department where patients consult doctors without being admitted to the hospital.",

    "ipd":
    "IPD (Inpatient Department) is where patients are admitted to the hospital for treatment and observation.",

    "mri":
    "MRI (Magnetic Resonance Imaging) is an imaging technique that uses magnetic fields and radio waves to create detailed images of organs and tissues.",

    "ct scan":
    "CT Scan (Computed Tomography) uses X-rays and computer processing to create detailed cross-sectional images of the body.",

    "xray":
    "X-ray is an imaging technique used to examine bones, lungs and certain internal organs.",

    "ultrasound":
    "Ultrasound uses high-frequency sound waves to produce images of internal organs and is commonly used during pregnancy.",

    "blood bank":
    "A Blood Bank collects, tests, stores and supplies blood for patients who need transfusions.",

    "ambulance":
    "An ambulance is a specially equipped vehicle used to transport patients during medical emergencies.",

    "emergency":
    "Emergency medical services provide immediate treatment for serious injuries and life-threatening conditions.",

    "diabetes":
    "Diabetes is a condition in which the body cannot properly regulate blood sugar levels due to insufficient insulin or insulin resistance.",

    "blood pressure":
    "Blood pressure is the force of blood pushing against the walls of arteries. High blood pressure can increase the risk of heart disease and stroke.",

    "hypertension":
    "Hypertension is another name for high blood pressure.",

    "fever":
    "Fever is a temporary increase in body temperature, usually caused by an infection.",

    "covid":
    "COVID-19 is a viral respiratory disease caused by the SARS-CoV-2 virus.",

    "first aid":
    "First aid is the immediate assistance given to an injured or ill person before professional medical care is available."
}


def medical_response(question):

    question = question.lower()

    for key, value in medical_dictionary.items():

        if key in question:
            return value

    return (
        "Sorry, I can only answer general healthcare questions. "
        "For hospital-specific information, please ask about CPR Hospital."
    )


if __name__ == "__main__":

    while True:

        q = input("Medical Question : ")

        if q.lower() == "exit":
            break

        print()
        print(medical_response(q))
        print("-" * 70)