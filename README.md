# Wurst Client v7

# 😄本项目基于原版修改，去除部分危险作弊的功能，保留一些“感觉不算作弊的功能”😄

- **下载：** [https://www.wurstclient.net/download/](https://go.wimods.net/from/github.com/Wurst-Imperium/Wurst7?to=https%3A%2F%2Fwww.wurstclient.net%2Fdownload%2F%3Futm_source%3DGitHub%26utm_medium%3DWurst7%2Brepo)

- **安装指南：** [https://www.wurstclient.net/tutorials/how-to-install/](https://go.wimods.net/from/github.com/Wurst-Imperium/Wurst7?to=https%3A%2F%2Fwww.wurstclient.net%2Ftutorials%2Fhow-to-install%2F%3Futm_source%3DGitHub%26utm_medium%3DWurst7%2Brepo)

- **功能列表：** [https://www.wurstclient.net/](https://go.wimods.net/from/github.com/Wurst-Imperium/Wurst7?to=https%3A%2F%2Fwww.wurstclient.net%2F%3Futm_source%3DGitHub%26utm_medium%3DWurst7%2Brepo)

- **Wiki：** [https://wurst.wiki/](https://go.wimods.net/from/github.com/Wurst-Imperium/Wurst7?to=https%3A%2F%2Fwurst.wiki%2F%3Futm_source%3DGitHub%26utm_medium%3DWurst7%2Brepo)





## 安装

Wurst 7 可以像其他任何 Fabric 模组一样安装。以下是基本的安装步骤：

1. 运行 Fabric 安装程序。
2. 将 Wurst Client 和 Fabric API 添加到你的 mods 文件夹中。

如果你需要更详细的说明，或者在安装过程中遇到任何问题，请参阅 [Wurst 7 完整安装指南](https://go.wimods.net/from/github.com/Wurst-Imperium/Wurst7?to=https%3A%2F%2Fwww.wurstclient.net%2Ftutorials%2Fhow-to-install%2F%3Futm_source%3DGitHub%26utm_medium%3DWurst7%2Brepo)。

另外，这一点应该不言自明：你必须拥有一份已获授权的 Minecraft Java 版，才能使用 Wurst。Wurst 是一个作弊客户端，而不是盗版客户端。

## 开发环境搭建

> [!IMPORTANT]
> 请确保已安装 [Java Development Kit 25](https://adoptium.net/temurin/releases?version=25&os=any&arch=any)。使用其他版本将无法正常工作。


### 使用 VSCode / Cursor 开发

> [!TIP]
> 你可能需要安装 [Extension Pack for Java](https://go.wimods.net/from/github.com/Wurst-Imperium/Wurst7?to=https%3A%2F%2Fmarketplace.visualstudio.com%2Fitems%3FitemName%3Dvscjava.vscode-java-pack) 来简化开发。

1. 克隆仓库：

   ```pwsh
   git clone https://github.com/Wurst-Imperium/Wurst7.git
   cd Wurst7
   ```

2. 生成源码：

   ```pwsh
   ./gradlew genSources vscode
   ```

3. 在 VSCode / Cursor 中打开 `Wurst7` 文件夹。

4. **可选：** 在 VSCode 设置中，将 `java.format.settings.url` 设为 `https://raw.githubusercontent.com/Wurst-Imperium/Wurst7/master/codestyle/formatter.xml`，并将 `java.format.settings.profile` 设为 `Wurst-Imperium`。



## 翻译

要在游戏内启用翻译，请前往 Wurst Options > Translations > ON。

提交翻译的首选方式是通过 GitHub 上的 Pull Request。翻译文件位于[此文件夹](https://go.wimods.net/from/github.com/Wurst-Imperium/Wurst7?to=https://github.com/Wurst-Imperium/Wurst7/tree/master/src/main/resources/assets/wurst/translations)。

功能（hack/命令等）的名称应始终保留英文。这样可以确保无论使用哪种语言设置，所有人都能使用相同的命令、按键绑定等，也便于与使用其他语言版本 Wurst 的人交流。

## 许可证

本代码基于 GNU General Public License v3 授权。**你只能在与相同许可证开源的客户端中使用此代码！不允许将其用于闭源/专有客户端！**
