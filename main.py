import pandas as pd
import pyarrow.parquet as pq
import os
import re

def write_features_parquet(features: list[str], csv_file: str) -> list:
    current_dir = os.path.dirname(os.path.abspath(__file__))
    csv_file_path = os.path.join(current_dir, "lists", csv_file)
    with open(csv_file_path, "r", encoding="utf-8") as file:
        content = file.readlines()
        return [1 if feat.strip() in features else 0 for feat in content]

def extract_features_parquet(content: str, regex: str, csv_file: str) -> list:
    """Features'ları extract edip binary list döndür"""
    content_features = re.findall(regex, content)
    features = set(content_features)
    return write_features_parquet(features, csv_file)


def get_feature_names():
    feature_names = ['file_name']
    
    csv_files = [
        "1_List_Permissions.csv",
        "2_List_Services.csv", 
        "3_List_Actions.csv",
        "4_List_Categories.csv",
        "5_List_Metadata.csv"
    ]
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    for csv_file in csv_files:
        csv_file_path = os.path.join(current_dir, "lists", csv_file)
        with open(csv_file_path, "r", encoding="utf-8") as file:
            features = [line.strip() for line in file.readlines()]
            feature_names.extend(features)
    
    feature_names.append('label')
    return feature_names


column_names = get_feature_names()


batch_data = []
batch_size = 1000  

malware_xml_folder_path = "./benign_xml"
for i, xml_filename in enumerate(os.listdir(malware_xml_folder_path)):
    if xml_filename.endswith(".xml"):
        xml_file_path = os.path.join(malware_xml_folder_path, xml_filename)
        file_name = xml_filename.split('.')[0]
        
        with open(xml_file_path, "r", encoding="utf-8") as file:
            content = file.read()
        
        permissions = extract_features_parquet(content, r'permission\.([\w.]+)', "1_List_Permissions.csv")
        services = extract_features_parquet(content, r'service\.([\w.]+)', "2_List_Services.csv")
        actions = extract_features_parquet(content, r'action\.([\w.]+)', "3_List_Actions.csv")
        categories = extract_features_parquet(content, r'category\.([\w.]+)', "4_List_Categories.csv")
        metadata = extract_features_parquet(content, r'meta-data android:name="([^"]+)"', "5_List_Metadata.csv")
        
        
        all_features = [file_name] + permissions + services + actions + categories + metadata + [0]
        
        
        row_data = dict(zip(column_names, all_features))
        
        batch_data.append(row_data)
        
       
        if len(batch_data) >= batch_size:
            df_batch = pd.DataFrame(batch_data)
            df_batch.to_parquet(f'benign_parquet/benign_features_batch_{i//batch_size}.parquet', 
                              compression='snappy', index=False)
            batch_data = []
            print(f"Batch {i//batch_size} yazıldı")

if batch_data:
    df_batch = pd.DataFrame(batch_data)
    df_batch.to_parquet(f'benign_features_final.parquet', 
                      compression='snappy', index=False)