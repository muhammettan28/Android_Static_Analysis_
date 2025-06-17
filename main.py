import re

def write_permissions(features: list[str]):
    """for i, feature in enumerate(features):
        print(f"{i}: {feature}")"""
        
    with open("lists/1_List_Permissions.csv","r",encoding="utf-8") as file:
        content=file.readlines()
        print(features)
        #sayac:int=0
        for perm in content:
            perm = perm.strip()
            if perm in features:
                with open("permission.csv","a",encoding="utf-8") as permission_file:
                    permission_file.write("1,")
            else:
                
                with open("permission.csv","a",encoding="utf-8") as permission_file:
                    permission_file.write("0,")
                
                

def extract_permissions(content: str):
    permissions = re.findall(r'permission\.([\w.]+)', content)
    features : list[str] = []
    for perm in permissions:
        features.append(perm)
    
    write_permissions(features)
    
    
def write_services(features: list[str]):
    
    with open("lists/2_List_Services.csv","r",encoding="utf-8") as file:
        content = file.readlines()
    
        for serv in content:
            serv = serv.strip()
            if serv in features:
                with open("service.csv","a",encoding="utf-8") as service_file:
                    service_file.write("1,")
            else:
                with open("service.csv","a",encoding="utf-8") as service_file:
                    service_file.write("0,")
                    
                    
def extract_services(content: str):
    services = re.findall(r'service\.([\w.]+)', content)
    features: list[str] = []
    for serv in services:
        features.append(serv)
        
    write_services(features)
    


def write_actions(features: list[str]):
    
    with open("lists/3_List_Actions.csv","r",encoding="utf-8") as file:
        content = file.readlines()
    
        for act in content:
            act = act.strip()
            if act in features:
                with open("action.csv","a",encoding="utf-8") as action_file:
                    action_file.write("1,")
            else:
                with open("action.csv","a",encoding="utf-8") as action_file:
                    action_file.write("0,")
                    
def extract_actions(content:str):
    actions = re.findall(r'action\.([\w.]+)', content)     
    features : list[str] = []
    
    for act in actions:
        features.append(act)
    
    write_actions(features)
         


def write_categories(features: list[str]):
    
    with open("lists/4_List_Categories.csv","r",encoding="utf-8") as file:
        content = file.readlines()
    
        for cat in content:
            cat = cat.strip()
            if cat in features:
                with open("category.csv","a",encoding="utf-8") as category_file:
                    category_file.write("1,")
            else:
                with open("category.csv","a",encoding="utf-8") as category_file:
                    category_file.write("0,")
                    
def extract_categories(content:str):
    categories = re.findall(r'category\.([\w.]+)', content)     
    features : list[str] = []
    
    for cat in categories:
        features.append(cat)
    
    write_categories(features)

def write_metadata(features: list[str]):
    
    with open("lists/5_List_Metadata.csv","r",encoding="utf-8") as file:
        content = file.readlines()
    
        for cat in content:
            cat = cat.strip()
            if cat in features:
                with open("metadata.csv","a",encoding="utf-8") as category_file:
                    category_file.write("1,")
            else:
                with open("metadata.csv","a",encoding="utf-8") as category_file:
                    category_file.write("0,")
    

def extract_metadata(content:str):
    metadata =re.findall(r'meta-data android:name="([^"]+)"', content) 
    features : list[str] = []
    for met in metadata:
        features.append(met)
    write_metadata(features)
    
with open("AndroidManifest.xml", "r", encoding="utf-8") as file:
    content = file.read()
    #extract_permissions(content)
    #extract_services(content)
    #extract_actions(content)
    extract_categories(content)
