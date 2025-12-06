你说的是对的~WSL（Windows子系统）依赖Hyper-V虚拟化技术，而雷电模拟器的虚拟化引擎会和Hyper-V冲突，所以确实需要通过修改系统启动项来切换状态，具体操作步骤如下：


### 一、切换为WSL可用状态（开启Hyper-V）
1. 打开**管理员权限的命令提示符/Windows PowerShell**：
   - 按下`Win+S`搜索“cmd”，右键“命令提示符”→选择“以管理员身份运行”。
2. 在终端中输入命令并回车：
   ```cmd
   bcdedit /set hypervisorlaunchtype auto
   ```
3. 等待命令执行完成后，**重启电脑**，重启后WSL即可正常运行。


### 二、切换为雷电模拟器可用状态（关闭Hyper-V）
1. 同样打开**管理员权限的命令提示符/Windows PowerShell**；
2. 输入命令并回车：
   ```cmd
   bcdedit /set hypervisorlaunchtype off
   ```
3. 命令执行完成后，**重启电脑**，重启后雷电模拟器即可正常运行。


要不要我帮你整理一份**操作命令的快捷复制清单**，方便你直接粘贴使用？