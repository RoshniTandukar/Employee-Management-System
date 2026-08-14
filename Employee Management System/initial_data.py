# Run this ONCE only to set up all data

employees = [
    "B001,David Tan,CEO,45,Kuala Lumpur,15000,david.tan@company.com,boss123",
    "M001,Sarah Lee,HR Manager,35,Petaling Jaya,8000,sarah.lee@company.com,mgr456",
    "E001,Ahmad Razif,Software Engineer,28,Kuala Lumpur,5500,ahmad.razif@company.com,pass123",
    "E002,Priya Nair,UI/UX Designer,25,Petaling Jaya,4800,priya.nair@company.com,priya456",
    "E003,James Lim,Data Analyst,30,Shah Alam,5200,james.lim@company.com,james789",
    "E004,Nurul Ain,Frontend Developer,26,Cyberjaya,4900,nurul.ain@company.com,nurul321",
    "E005,Rajan Kumar,Backend Developer,32,Subang Jaya,6000,rajan.kumar@company.com,rajan654",
]

with open("employee.txt", "w") as f:
    for line in employees:
        f.write(line + "\n")
print("employee.txt done!")

enquiries = [
    "E001,Ahmad Razif,2026-03-19 09:00,When will the new office laptops be distributed?",
    "E003,James Lim,2026-03-19 10:30,Can I get access to the company VPN for remote work?",
    "E002,Priya Nair,2026-03-19 11:00,What is the process to request additional software licenses?",
    "E005,Rajan Kumar,2026-03-19 14:00,Is there a schedule for the upcoming system maintenance?",
    "E004,Nurul Ain,2026-03-19 15:30,Who should I contact regarding issues with my ID card?",
]

with open("enquiries.txt", "w") as f:
    for line in enquiries:
        f.write(line + "\n")
print("enquiries.txt done!")

suggestions = [
    "E001,Ahmad Razif,2026-03-19 09:15,Weekly team sync meetings every Monday would be helpful.",
    "E002,Priya Nair,2026-03-19 10:45,Standing desks would improve employee health and productivity.",
    "E004,Nurul Ain,2026-03-19 11:30,A buddy system for new employees would help them settle faster.",
    "E003,James Lim,2026-03-19 14:15,A quiet zone in the office would help during deep work sessions.",
    "E005,Rajan Kumar,2026-03-19 15:00,The cafeteria menu should offer healthier meal options.",
]

with open("suggestions.txt", "w") as f:
    for line in suggestions:
        f.write(line + "\n")
print("suggestions.txt done!")

print("\nAll files ready!")