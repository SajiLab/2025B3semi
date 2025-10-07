import color_convert
from imagemat import ImageMat

# 画像読み込み関数
def read_image(filename):
    '''
    画像読み込み関数

    Parameters
    ----------
    filename : 画像ファイル名

    Returns
    -------
    image_mat : ImageMatオブジェクト
    '''
    image_mat = ImageMat()
    
    with open(filename, 'rb') as image_file:
        # ファイルサイズを取得
        image_file.seek(0, 2)  # ファイルの終わりへ
        size = image_file.tell()  # 現在のファイルポインタ位置 = ファイルサイズ
        print(f"file_size: {size}")
        
        # ファイルの最初に戻る
        image_file.seek(0)
        
        # ヘッダーを読み込み
        image_mat.m_header = list(image_file.read(54))
        
        # 画像サイズとピクセルデータの情報を抽出
        image_mat.m_width = image_mat.m_header[18] + \
                            image_mat.m_header[19] * 256 + \
                            image_mat.m_header[20] * 256**2 + \
                            image_mat.m_header[21] * 256**3
        
        image_mat.m_height = image_mat.m_header[22] + \
                             image_mat.m_header[23] * 256 + \
                             image_mat.m_header[24] * 256**2 + \
                             image_mat.m_header[25] * 256**3
        
        image_mat.m_length = image_mat.m_header[34] + \
                             image_mat.m_header[35] * 256 + \
                             image_mat.m_header[36] * 256**2 + \
                             image_mat.m_header[37] * 256**3
        
        # ピクセルデータを読み込み
        image_mat.m_pixels = list(image_file.read(image_mat.m_length))
        
        print(f"loaded image: {image_mat.m_width} x {image_mat.m_height}")
    
    return image_mat

# 画像書き込み関数
def write_image(image, filename):
    '''
    画像書き込み関数

    Parameters
    ----------
    image : ImageMatオブジェクト
    filename : 書き込み先の画像ファイル名

    Returns
    -------
    None : 戻り値はありません
    '''
    if image.m_ch == 1:
        pseudo_gray = color_convert.gray2color(image)
        write_image(pseudo_gray, filename)
        return
    
    with open(filename, 'wb') as image_file:
        image_header = image.m_header.copy()
        
        # ヘッダーにファイルサイズの情報を格納する処理
        # 画像サイズを再計算
        a = image.m_length + 54
        for i in range(2, 6):
            image_header[i] = a % 256
            a //= 256

        width = image.m_width
        for i in range('数値', '数値'):
            '''
            処理を記述
            '''
        
        height = image.m_height
        for i in range('数値', '数値'):
            '''
            処理を記述
            '''
        
        image_header[26] = 1

        image_header['数値'] = image.m_ch * 8
        
        length = image.m_length
        for i in range('数値', '数値'):
            '''
            処理を記述
            '''
        
        # ヘッダーとピクセルデータを書き込み
        image_file.write(bytearray(image_header))
        image_file.write(bytearray(image.m_pixels))
        
        print(f"wrote image: {image.m_width} x {image.m_height}")


# # 使用例
# if __name__ == "__main__":
#     img = read_image("img/cube.bmp")
#     write_image(img, "output_image.bmp")
