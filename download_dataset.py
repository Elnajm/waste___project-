from roboflow import Roboflow

rf = Roboflow(api_key="OLjvqKebaA2Pv2ax2RwV")
project = rf.workspace("projectsssss-7rw7f").project("garbage-classification-2pfjx")
version = project.version(1)
dataset = version.download("yolov8")

print("Dataset downloaded to:", dataset.location)
