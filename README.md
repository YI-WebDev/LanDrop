<div align="center">

# LanDrop

**PC とスマホのあいだで、ブラウザだけでファイルを送り合う。**
同じ Wi-Fi の中だけで動くファイル転送アプリです。スマホにアプリを入れる必要はありません。

<p>
  <img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-0F766E?style=for-the-badge&labelColor=302D41" />
  <img alt="PC: Windows | macOS" src="https://img.shields.io/badge/PC-Windows%20%7C%20macOS-0F766E?style=for-the-badge&labelColor=302D41" />
  <img alt="Network: LAN only" src="https://img.shields.io/badge/Network-LAN%20only-0F766E?style=for-the-badge&labelColor=302D41" />
</p>

<p>
  <a href="#特徴">特徴</a>
  ·
  <a href="#インストール">インストール</a>
  ·
  <a href="#安全性">安全性</a>
  ·
  <a href="#接続できないとき">接続できないとき</a>
  ·
  <a href="#開発">開発</a>
</p>

</div>

<hr />

## 特徴

| 機能 | できること |
| --- | --- |
| **接続** | PC の画面に出る QR コードを、iPhone は Safari、Android は Chrome で読み取るだけ。読めなければ「URL をコピー」で写した URL を入力。URL は起動のたびに変わる |
| **スマホへ送る** | PC の画面にファイルをドロップ。スマホの「受け取る」に数秒で出て、タップで保存 |
| **PC へ送る** | スマホの「送る」で複数のファイルを選択。1 ファイルずつ順番に送って進捗を表示し、失敗したものだけ再送できる。PC の画面の「届いたファイル」にサムネイル付きで並ぶ |
| **PC の画面** | LanDrop 自身のウィンドウ（WebView2）。QR コード・共有・届いたファイル・覚えているスマホをまとめて扱う |
| **2 回目から** | 一度つないだスマホは QR コードなしで開ける。最初の接続のあと `http://landrop-<PC名>.local:8765` のような名前のアドレスに移るので、ホーム画面に追加しておけば PC の IP アドレスが変わっても開ける（iPhone は共有ボタン、Android は ︙ メニューから「ホーム画面に追加」）。ポートは前回と同じ番号を使う |
| **覚えているスマホ** | 30 日間使わなければ自動で忘れる。PC の画面で個別に解除でき、`--forget-devices` を付けて起動するとすべて忘れる |
| **同じ名前** | 上書きせず、`写真 (1).jpg` のように自動で改名 |
| **大容量** | `.part` に少しずつ書くので、全体をメモリに読み込まない。1 ファイル 10 GB まで |
| **自動停止** | 「停止」を押すか PC の画面を閉じたとき、または 30 分間操作がないとき（転送中は止めない） |
| **フォルダ** | 共有は `~/LanDrop/share`、受信は `~/LanDrop/received`（Windows では `C:\Users\<ユーザー名>\LanDrop\…`） |
| **オフライン** | インターネットを経由しない。CDN や外部フォントも使わない |
| **デザイン** | スマホと PC の画面で同じデザインシステム。ダークモードにも対応 |

## インストール

使う OS の上で一度だけビルドする。

```powershell
# Windows（PowerShell）
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
.\.venv\Scripts\python.exe packaging\build.py    # → dist\LanDrop-Setup-<版>.exe と dist\LanDrop.exe
```

```bash
# macOS（ターミナル）
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-build.txt
.venv/bin/python packaging/build.py             # → dist/LanDrop.app
```

- **インストーラー** — Windows では [Inno Setup 6](https://jrsoftware.org/isinfo.php) が入っていれば一緒に作る。管理者の権限なしで `%LOCALAPPDATA%\Programs\LanDrop` に入れ、スタートメニューに登録（デスクトップのショートカットは選んだときだけ）。「設定 → アプリ」からアンインストールでき、`~/LanDrop` は消さない
- **単体のアプリ** — `LanDrop.exe` / `LanDrop.app` はそのままダブルクリックで動く。ターミナルのウィンドウは開かない。macOS 版はまだ実機で確かめていない
- **Python から** — `pip install -r requirements.txt` のあと `python -m landrop`。Python 3.11 以上（3.11 と 3.15 でテスト済み）。pywebview がなければ Edge／Chrome のアプリ用のウィンドウで開く。WSL2 では WSL の中ではなく Windows 側で起動
- **ファイアウォール** — 初めて起動したときに確認が出たら、**プライベート ネットワーク** だけを許可。LanDrop は設定を自動で変えない
- **記録** — `~/LanDrop/LanDrop.log`。起動できないときは理由をダイアログで知らせる

起動オプションは、アプリならショートカットのプロパティの「リンク先」の最後に `--ip 192.168.1.10` のように足す。

| オプション | 内容 |
| --- | --- |
| `--ip` | 待ち受ける LAN の IPv4 アドレス（既定: VPN や仮想アダプターを除いて自動で選ぶ） |
| `--port` | 待ち受けるポート（既定: 前回と同じ番号。初めては `8765`。使用中なら空きを探す） |
| `--share` | スマホへ渡すファイルのフォルダ（既定: `~/LanDrop/share`） |
| `--received` | スマホから届いたファイルの保存先（既定: `~/LanDrop/received`） |
| `--max-size` | スマホから受け取る 1 ファイルの上限（既定: `10GB`。`500MB` などで指定） |
| `--timeout` | 無操作で自動停止するまでの分数（既定: `30`。`0` で止めない） |
| `--no-open` | 起動時に PC の画面を開かない |
| `--forget-devices` | 覚えているスマホをすべて忘れてから起動する |

## 安全性

- **暗号化なし** — 通信は HTTP。公共 Wi-Fi・ホテル・カフェなど、知らない人と共有するネットワークでは使わない
- **トークン** — 起動ごとに `secrets.token_urlsafe(32)` で作り、`compare_digest` で照合。QR コードや URL を知っている人は誰でも接続できるので、他の人に見せない。停止すると使えなくなる
- **Cookie** — HttpOnly・SameSite=Lax。発行したら、トークンのない URL へリダイレクト
- **端末の鍵** — 覚えたスマホには端末ごとの鍵を Cookie で渡し、`~/LanDrop/devices.json` には SHA-256 のハッシュだけを残す。同じ Wi-Fi で通信を盗み見られると使われるおそれがあるので、使わなくなったスマホは PC の画面で解除
- **名前のアドレス** — 移るときは 2 分間・1 回だけ使える鍵で Cookie を渡し直す。同じ LAN の機器は名前のアドレスに偽の応答を返せるので、信頼できるネットワークでだけ使う
- **未認証** — ファイル名・フォルダ構成・PC 名を返さない。ログにトークンを残さない
- **待ち受け** — LAN のアドレスだけ。Host ヘッダーはそのアドレス、名前のアドレス、`localhost` だけ許す
- **PC の画面** — `127.0.0.1` だけで、別のトークンと SameSite=Strict の Cookie を使う
- **ヘッダー** — CORS なし、`Origin` を確認、`nosniff`・CSP、ダウンロードは `attachment`
- **パスとファイル名** — パス要素を除き、フォルダの直下か確かめる。リンクと隠しファイルは対象外。NFC に正規化し、`CON` などの予約名・使えない文字・末尾の `.` を直す
- **サイズ** — 上限を超えるもの、空き容量が 256 MB を切りそうなものは受け付けない
- **作らない** — 削除 API、任意のパスを指定する API、届いたファイルを開く操作

## 接続できないとき

| 確かめること | 対処 |
| --- | --- |
| **同じ Wi-Fi か** | スマホと PC が同じルーターか。スマホがモバイル通信や VPN になっていないか |
| **端末間の遮断** | ゲスト用の SSID や「プライバシーセパレーター」をやめ、通常の SSID につなぐ |
| **ファイアウォール** | LanDrop（または Python）の受信を「プライベート」でだけ許可する |
| **パブリック** | 注意が出たら、信頼できる場所に限りネットワークを「プライベート」にする |
| **アドレス** | 上部のアドレスがスマホと同じネットワークか。違えば `--ip` で指定する |
| **画面が開かない** | `~/LanDrop/LanDrop.log` にある「PC の画面」の URL をブラウザで開く |
| **接続が切れた** | PC で LanDrop が動いているか。「QR コードを読み取ってください」と出たら、登録が解除されたか期限が切れたので、読み取り直す |
| **ホーム画面から開けない** | ポートが変わったか（PC の画面に注意が出る）、IP アドレスで追加していて PC のアドレスが変わった。QR コードを読み取り直し、ホーム画面に追加し直す |
| **名前のアドレス** | ファイアウォールの許可に UDP 5353（mDNS）も含まれているか。Android は機種によって `.local` の名前を引けない |
| **Safari 以外** | iPhone の設定 > プライバシーとセキュリティ > ローカルネットワーク でオン |

## 開発

```bash
python -m pip install -r requirements-dev.txt   # テスト用の依存
python -m pytest                                # 単体テスト
python packaging/build.py                       # アプリとインストーラー（dist/）
```

コードは `landrop/`、画面は `landrop/static/`（`ui.css` がデザインシステム）、アプリにまとめる仕組みは `packaging/` にある。
