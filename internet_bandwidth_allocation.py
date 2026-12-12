internet=500
IT=100
HR=80
COM=90
CHEM=110



total=IT + HR + COM + CHEM
remaining_bandwidth=internet - total

print(f"remaing bandwith {remaining_bandwidth}")

IT_per=IT/total*100
HR_per=HR/total*100
COM_per=COM/total*100
CHEM_per=CHEM/total*100

print(f"""
    IT department allocate {IT_per:.2f} Mbps
    HR department allocate {HR_per:.2f} Mbps
    COM department allocate {COM_per:.2f} Mbps
    CHEM department allocate {CHEM_per:.2f} Mbps

""")