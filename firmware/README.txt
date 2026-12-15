Arduino に書き込むスケッチ（INA226_BatteryChecker）
==================================================

このフォルダの ina226_logger\ina226_logger.ino を Arduino に 1 回だけ書き込みます。
INA226_Monitor で使っていた Arduino なら書き込み済みなので不要です。
新品の Arduino（UNO R4 を含む）は、書き込まないとこのアプリでは動きません。

書き込み方
1. Arduino IDE を入れて、Arduino を USB で PC につなぐ
2. UNO R4 のときだけ：ボードマネージャで「Arduino UNO R4 Boards」をインストール
3. ina226_logger フォルダの中の ina226_logger.ino をダブルクリックして Arduino IDE で開く
   （フォルダ名とファイル名は変えないでください。Arduino IDE はフォルダ名＝スケッチ名で開きます）
4. ボード（Arduino Uno、または Arduino UNO R4 Minima / WiFi）とポートを選んで「書き込み」
5. 書き込んだら Arduino IDE を閉じる（開いたままだとアプリから接続できません）

配線（INA226-1A → Arduino UNO）
  黒(GND)→GND　赤(5V)→5V　黄(SDA)→A4　白(SCL)→A5
  UNO R4 WiFi の Qwiic コネクタは使いません。

アプリで「接続」したとき、右下に「周期 40 ms」と出れば書き込みは成功です。
