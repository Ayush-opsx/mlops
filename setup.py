from setuptools import find_packages,setup
def get_req(file_path):
    with open(file_path) as file_obj:
         lines=file_obj.readlines()
         lines=[line.replace("\n","") for line in lines]
         return lines
setup(
    name='mlproj',
    version='0.0.1',
    packages=find_packages(),
    install_requires=get_req("requirement.txt"),
    author='ayush',
    author_email='ayush.dass2002@gmail.com'    
)
