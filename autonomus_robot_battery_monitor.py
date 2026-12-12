battery=100

movement=5
object_detection=3
heavy_lifting=12

if movement:
    battery=100-5
    print(f"remaining battery after movement : {battery}%")

if object_detection:
    battery=100-3
    print(f"remaining battery after object detection : {battery}")