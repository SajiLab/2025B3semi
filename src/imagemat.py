class ImageMat:
    '''
    画像データを格納するクラス

    Attributes
    ----------
    m_header : list
        画像のヘッダー情報を格納するリスト
    m_width : int
        画像の幅（ピクセル数）
    m_height : int
        画像の高さ（ピクセル数）
    m_length : int
        画像のデータ長（ピクセル数 × チャンネル数）
    m_pixels : list
        画像のピクセルデータを格納するリスト
    m_ch : int
        画像のチャンネル数（例：3はRGB、1はグレースケール）
        
    Methods
    -------
    get_pixel(x, y, channel)
        指定した位置とチャンネルのピクセル値を取得する
    set_pixel(x, y, channel, value)
        指定した位置とチャンネルのピクセル値を設定する
    '''
    def __init__(self):
        self.m_header = [0] * 54
        self.m_width = 0
        self.m_height = 0
        self.m_length = 0
        self.m_pixels = [0]*self.m_length
        self.m_ch = 3
    
    def get_pixel(self, x, y, channel):
        return self.m_pixels[(y * self.m_width + x) * self.m_ch + channel]

    def set_pixel(self, x, y, channel, value):
        self.m_pixels[(y * self.m_width + x) * self.m_ch + channel] = value