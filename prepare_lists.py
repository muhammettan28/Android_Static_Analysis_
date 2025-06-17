import re
import os

def prepare_csv_files(content: str, regex, csv_file) -> None:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file_path = os.path.join(current_dir, "lists",csv_file )
    
    features = re.findall(regex, content)
    with open( csv_file_path , "r", encoding="utf-8") as feature_file:
        existing_features = feature_file.read().splitlines()
        
        missing_features : set(str) = set()
        
        for feat in features:
            if  feat not in existing_features:
                missing_features.add(feat)
   
    if missing_features:
        with open(csv_file_path, "a", encoding="utf-8") as feature_file:
            for m_feat in missing_features:
                feature_file.write(f"\n{m_feat}")



xml_folder_path = "./xml"

for xml_filename in os.listdir(xml_folder_path):
    if xml_filename.endswith(".xml"): 
        xml_file_path = os.path.join(xml_folder_path, xml_filename)
        print("xml_file_path: ",xml_file_path)
        with open(xml_file_path, "r", encoding="utf-8") as file:
            content = file.read()
            prepare_csv_files(content,r'permission\.([\w.]+)', "1_List_Permissions.csv")
            prepare_csv_files(content,r'service\.([\w.]+)', "2_List_Services.csv")
            prepare_csv_files(content,r'action\.([\w.]+)', "3_List_Actions.csv")
            prepare_csv_files(content,r'category\.([\w.]+)', "4_List_Categories.csv")
            prepare_csv_files(content, r'meta-data android:name="([^"]+)"', "5_List_Metadata.csv")