import re
import os

def write_features(features: list[str],csv_file):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file_path = os.path.join(current_dir, "lists",csv_file )
    with open(csv_file_path,"r",encoding="utf-8") as file:
        content=file.readlines()
        for feat in content:
            feat = feat.strip()
            if feat in features:
                with open("features.csv","a",encoding="utf-8") as feature_file:
                    feature_file.write(",1")
            else:
                with open("features.csv","a",encoding="utf-8") as feature_file:
                    feature_file.write(",0")




def extract_features(content: str, regex, csv_file) -> None:
    content_features = re.findall(regex, content)
    features : set(str) = set()
    
    for c_feat in content_features:
        features.add(c_feat)
    
    print("features: ", features)
    write_features(features,csv_file)
    
benign_xml_folder_path = "./benign_xml"
malware_xml_folder_path = "./malware_xml"

for xml_filename in os.listdir(benign_xml_folder_path):
    if xml_filename.endswith(".xml"): 
        xml_file_path = os.path.join(benign_xml_folder_path, xml_filename)
        file_name= xml_filename.split('.')[0]
        label = 0  # 0 for benign , 1 for malware
        with open(xml_file_path, "r", encoding="utf-8") as file:
            content = file.read()
            
            with open("features.csv","a",encoding="utf-8") as feature_file:
                     feature_file.write(f"{file_name},0")
            extract_features(content,r'permission\.([\w.]+)', "1_List_Permissions.csv" )
            extract_features(content,r'service\.([\w.]+)', "2_List_Services.csv")
            extract_features(content,r'action\.([\w.]+)', "3_List_Actions.csv")
            extract_features(content,r'category\.([\w.]+)', "4_List_Categories.csv")
            extract_features(content, r'meta-data android:name="([^"]+)"', "5_List_Metadata.csv")
            with open("features.csv","a",encoding="utf-8") as feature_file:
                    feature_file.write(f",{label}")
