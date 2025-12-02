from roboflow import Roboflow

rf = Roboflow(api_key="OLjvqKebaA2Pv2ax2RwV")
project = rf.workspace("salih-xshpk").project("birlesik")
version = project.version(2)
dataset = version.download("yolov8")

print("Dataset downloaded to:", dataset.location)
