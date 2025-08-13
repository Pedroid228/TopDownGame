import subprocess

UE_Path = 'c:\\Unreal\\UE_5.5'
Project_Name = "TopDownGame"
Project_Path = f'i:\\Test_Build\\{Project_Name}'
Platform_Name = "Win64"
Package_Path = f'i:\\Test_Build\\Script_Build\\{Project_Name}'
Client_Config = "Shipping"
Build_Flags = "-cook -stage -archive -pak -package -allmaps"

Build_Cmd = f'{UE_Path}\\Engine\\Build\\BatchFiles\\RunUAT.bat \
            BuildCookRun \
            -project={Project_Path}\\{Project_Name}.uproject \
            -targetplatform={Platform_Name} \
            -clientconfig={Client_Config} \
            -archivedirectory={Package_Path} \
            {Build_Flags}'

subprocess.run(f'{Build_Cmd}', shell=True)