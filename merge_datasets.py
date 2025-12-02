import os
import shutil

# ----------------------------
# FINAL CLASS LIST AFTER MERGE
# ----------------------------
final_classes = [
    "organic",
    "cardboard",
    "paper",
    "plastic",
    "glass",
    "metal",
    "trash"
]

# MAP DATASET A (Garbage-Classification-1)
map_A = {
    "biological": "organic",
    "cardboard": "cardboard",
    "paper": "paper",
    "plastic": "plastic"
}

# MAP DATASET B (birlesik-2)
map_B = {
    "garbage": "trash",
    "trash": "trash",
    "glass": "glass",
    "metal": "metal",
    "paper": "paper"
}

# ----------------------------
# PATHS
# ----------------------------
DATA_A = r"datasets/Garbage-Classification-1"
DATA_B = r"datasets/birlesik-2"
OUT = r"datasets/merged_dataset"

if not os.path.exists(OUT):
    for split in ["train", "valid", "test"]:
        for cls in final_classes:
            os.makedirs(os.path.join(OUT, split, "images"), exist_ok=True)
            os.makedirs(os.path.join(OUT, split, "labels"), exist_ok=True)

def process_dataset(dataset_path, class_map, split_list=["train", "valid", "test"]):
    for split in split_list:
        img_dir = os.path.join(dataset_path, split, "images")
        lbl_dir = os.path.join(dataset_path, split, "labels")

        if not os.path.exists(img_dir):
            continue

        for file in os.listdir(img_dir):
            if not file.lower().endswith((".jpg", ".jpeg", ".png")):
                continue

            img_path = os.path.join(img_dir, file)
            lbl_path = os.path.join(lbl_dir, file.replace(".jpg", ".txt").replace(".png", ".txt"))

            out_img_dir = os.path.join(OUT, split, "images")
            out_lbl_dir = os.path.join(OUT, split, "labels")

            shutil.copy(img_path, out_img_dir)

            if os.path.exists(lbl_path):
                with open(lbl_path, "r") as f:
                    lines = f.readlines()

                new_lines = []
                for line in lines:
                    parts = line.strip().split()
                    old_class_id = int(parts[0])

                    # old class name
                    old_class_name = list(class_map.keys())[old_class_id]

                    # new unified class name
                    new_class_name = class_map[old_class_name]

                    # new class id
                    new_class_id = final_classes.index(new_class_name)

                    # replace id
                    parts[0] = str(new_class_id)
                    new_lines.append(" ".join(parts))

                with open(os.path.join(out_lbl_dir, file.replace(".jpg", ".txt").replace(".png", ".txt")), "w") as f:
                    f.write("\n".join(new_lines))


print("Processing Dataset A...")
process_dataset(DATA_A, map_A)

print("Processing Dataset B...")
process_dataset(DATA_B, map_B)

print("Merge completed! Final dataset saved in:", OUT)
