# 如何使用这些文件

## 在 Eclipse 中

右键点击项目，选择 `Properties` > `Java Code Style`。

在 `Clean Up` 下：
1. 启用项目特定设置
2. 导入 `cleanup.xml` 文件
3. 选择 `Wurst-Imperium` 配置
4. 点击 `Apply`

![Eclipse Clean Up 设置截图](https://img.wimods.net/github.com/Wurst-Imperium/Wurst7/codestyle?to=https://i.imgur.com/mHKDHvV.png)

在 `Code Templates` 下：
1. 启用项目特定设置
2. 导入 `templates.xml` 文件
3. 点击 `Apply`

![Eclipse Code Templates 设置截图](https://i.imgur.com/C2ciKnM.png)

在 `Formatter` 下：
1. 启用项目特定设置
2. 导入 `formatter.xml` 文件
3. 选择 `Wurst-Imperium` 配置
4. 点击 `Apply`

![Eclipse Formatter 设置截图](https://i.imgur.com/cj57gh9.png)

## 在 VSCode 中

在 VSCode 设置中，将 `java.format.settings.url` 设为：

```
https://raw.githubusercontent.com/Wurst-Imperium/Wurst7/master/codestyle/formatter.xml
```

并将 `java.format.settings.profile` 设为：

```
Wurst-Imperium
```

![VSCode java.format 设置截图](https://i.imgur.com/9W1s5Gj.png)

## 通过 Gradle

要检查代码格式是否正确，请运行：

```pwsh
./gradlew check
```

如果代码格式正确，会显示 `BUILD SUCCESSFUL`；否则会显示 `BUILD FAILED`。

要格式化代码，请运行：

```pwsh
./gradlew spotlessApply
```

如果你想同时检查代码风格并运行自动化测试，请运行：

```pwsh
./gradlew check runEndToEndTest --warning-mode fail
```

这大约需要运行一分钟。
