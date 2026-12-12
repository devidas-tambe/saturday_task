# satellite communication MOnitor

transmitted_packets = 70
successful_packets = 20
failed_packets = 10

print(f"""
    transmitted packets: {transmitted_packets}
    successful packets: {successful_packets}
    failed packets: {failed_packets}
""")
total_delivery=transmitted_packets + successful_packets + failed_packets

packet_delivery_per=(successful_packets/total_delivery)*100 

successful_delivery_per=(successful_packets/total_delivery)*100

if successful_delivery_per < 90:
    print("communication falure")

missing_packet = transmitted_packets - (successful_packets + failed_packets )
print(f"missing packets: {missing_packet}")