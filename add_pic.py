import os

FOLDER = os.getcwd()

flags = {}
locators = {}
maps = {}
jsons = {}
profiles = {}
links = {}


def get_data(folder, suffix, data):
    for root, dirs, files in os.walk(folder):
        for file in files:
            if not '.git' in root:
                if file.endswith(suffix):
                    key = file[:file.index('.')]
                    if suffix == '.json' and len(key) != 2:
                        continue
                    elif suffix == '.md' and key == key.upper():
                        continue
                    if suffix == '.png':
                        path = os.path.join(root.replace(os.path.join(FOLDER, 'country-profiles'), r'..'), file)
                        path = path.replace('\\', '/')
                        data[key] = path
                    else:
                        data[key] = os.path.join(root, file)
    # print(data)


get_data(os.path.join(FOLDER, 'factbook.json'), '.json', jsons)
get_data(os.path.join(FOLDER, 'country-profiles'), '.md', profiles)
get_data(os.path.join(FOLDER, 'country-profiles', 'media', 'flags'), '.png', flags)
get_data(os.path.join(FOLDER, 'country-profiles', 'media', 'locators'), '.png', locators)
get_data(os.path.join(FOLDER, 'country-profiles', 'media', 'maps'), '.png', maps)


def get_name(path, key):
    with open(path, 'r', encoding='utf8') as file:
        flag = False
        for line in file.readlines():
            if flag:
                name = line[line.index(':') + 1:]
                name = name.replace('"', '').strip()
                name = name.lower().replace(' ', '-')
                for c in "(),'":
                    name = name.replace(c, '')
                return name
            if key in line:
                flag = True


table = {
    'cf': 'congo-republic-of-the',
    'cg': 'congo-democratic-republic-of-the',
    'ga': 'gambia-the',
    'iv': 'cote-divoire',
    'fm': 'micronesia-federated-states-of',
    'um': 'united-states-pacific-island-wildlife-refuges',
    'bf': 'bahamas-the',
    'dr': 'dominican-republic',
    'kn': 'korea-north',
    'ks': 'korea-south',
    'la': 'laos',
    'ee': 'european-union',
    'sv': 'svalbard',
    'gz': 'gaza-strip',
    'oo': 'southern-ocean',
    'xo': 'indian-ocean',
    'xq': 'arctic-ocean',
    'zh': 'atlantic-ocean',
    'zn': 'pacific-ocean',
    'xx': 'world',
}

for key, path in jsons.items():
    profile_name = '???'
    if key in table:
        profile_name = table[key]
    else:
        profile_name = get_name(path, '"conventional short form":')
        if profile_name == 'none':
            profile_name = get_name(path, '"conventional long form":')
    if profile_name not in profiles:
        print(key, path, profile_name)
    else:
        links[profile_name] = key

for name, path in profiles.items():
    with open(path, 'r', encoding='utf8') as file:
        lines = file.readlines()
    with open(path, 'w', encoding='utf8', newline='\n') as file:
        line_num = 1
        for line in lines:
            file.write(line.replace('_total _', '_total_'))
            line_num += 1
            if line_num == 2:
                file.write('\n')
                if links[name] in flags:
                    file.write('![flag](' + flags[links[name]] + ')\n')
                if links[name] in locators:
                    file.write('![locator](' + locators[links[name]] + ')\n')
                if links[name] in maps:
                    file.write('![map](' + maps[links[name]] + ')\n')
