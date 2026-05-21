import torch
import torch.nn as nn

class VariableEncoder(nn.Module):
    def __init__(self, in_channels=24, embedding_dim=128):
        """
        in_channels: 输入的时间步长（比如你用过去24小时的数据预测）
        embedding_dim: 压缩后的特征维度
        """
        super(VariableEncoder, self).__init__()
        
        # 第一层卷积：提取基础空间特征
        self.conv1 = nn.Conv2d(in_channels, 64, kernel_size=3, padding=1)
        self.relu = nn.ReLU()
        
        # 第二层卷积：进一步压缩并增加非线性
        self.conv2 = nn.Conv2d(64, 128, kernel_size=3, stride=2, padding=1) # 形状会减半变成 (16, 32)
        
        # 全局池化：把空间特征变成一个向量
        self.global_pool = nn.AdaptiveAvgPool2d((1, 1))
        
        # 最后的线性层：映射到你想要的特征空间
        self.fc = nn.Linear(128, embedding_dim)

    def forward(self, x):
        # x 的形状: (Batch, Time, Lat, Lon) -> (16, 24, 32, 64)
        x = self.relu(self.conv1(x))
        x = self.relu(self.conv2(x))
        x = self.global_pool(x) # 形状变成 (Batch, 128, 1, 1)
        x = x.view(x.size(0), -1) # 拉平变成 (Batch, 128)
        x = self.fc(x)
        return x

# 测试模型
if __name__ == "__main__":
    # 模拟一个 Batch 的数据：16个样本，过去24小时，32x64分辨率
    fake_input = torch.randn(16, 24, 32, 64)
    encoder = VariableEncoder()
    output = encoder(fake_input)
    print(f"模型输入形状: {fake_input.shape}")
    print(f"模型输出（隐空间特征）形状: {output.shape}")