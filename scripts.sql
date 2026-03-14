USE Linebot;

CREATE TABLE Users (
	UserId INT PRIMARY KEY IDENTITY(1,1),
	
	UserName NVARCHAR(50)
)
CREATE TABLE UserSettings (
    -- 主鍵，自動遞增 (1,1)
    SettingId INT PRIMARY KEY IDENTITY(1,1),
    
    -- 字串欄位，使用 NVARCHAR 支援多國語系 (中文)
    Country NVARCHAR(60),
    City NVARCHAR(60),
    
    UserId INT FOREIGN KEY REFERENCES Users(UserId)
);