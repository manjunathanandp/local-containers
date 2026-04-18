If any requirements to be added to the central image then add it to the requirements.txt file in this folder. 

Run below commands to recreate the image

docker compose build
docker compose up -d

#password is myjupyter


In the actual codebase do the following steps

1) Attach to this central dev container named sm-jupyter-ds-central by opening command pallete and typing "Dev Containers: Attach to Running Container..."

2) Once the vs code window opens with dev containers then at the bottom right click on the python and as seen in image select the env with /opt/conda

![alt text](image.png)