incidents={
    "unauthorized reading of as student record":"Confidentiality",
    "Changing a mark without the permission":"Integrity",
    "Aportal outage during registration":"Availability"
}
for incidents,goal in incidents.items():
    print(f"{incidents}->{goal}")
