========================================
リモート接続
========================================

計算サーバーには、手元のパソコンからネットワーク越しに接続して作業する。
この章では、SSH による接続、鍵を使った認証、ファイルの転送、接続が切れても作業を続ける方法をまとめる。
以下では、計算サーバーのホスト名を ``server.example.com`` 、ユーザー名を ``bob`` とする(どちらも架空のものである)。
実際のホスト名やユーザー名は、サーバーの管理者に確認する。


SSH で接続する
========================================

``ssh`` は、ネットワーク越しにほかのコンピュータにログインし、そこでシェルを使うためのコマンドである。
macOS と Ubuntu のどちらにも最初から入っている。

.. code-block:: console

    $ ssh bob@server.example.com
    bob@server:~$                  # サーバーのシェルに切り替わった
    bob@server:~$ exit             # 接続を終了して、手元のシェルに戻る

初めて接続するときは、次のような確認が表示される。

.. code-block:: text

    The authenticity of host 'server.example.com' can't be established.
    ED25519 key fingerprint is SHA256:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx.
    Are you sure you want to continue connecting (yes/no/[fingerprint])?

これは、接続先が本物のサーバーかどうかを確かめるためのものである。
管理者から教えられた fingerprint と一致することを確認してから ``yes`` と入力する。
一度接続すると、サーバーの情報が ``~/.ssh/known_hosts`` に記録され、次からは表示されない。

.. warning::

    以前に接続したことのあるサーバーで、 ``WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!`` と表示されたら、接続を中止して管理者に確認する。
    サーバーの入れ替えなど正当な理由がある場合もあるが、通信が乗っ取られている可能性もあるからである。
    正当な変更だと確認できたら、 ``ssh-keygen -R server.example.com`` で古い記録を消してから接続し直す。


鍵による認証
========================================

パスワードの代わりに、鍵のペア(秘密鍵と公開鍵)を使って認証する方法がある。
パスワードを毎回入力しなくて済むうえ、パスワードを盗み見られる心配もないので安全である。
サーバーによっては、鍵による認証しか認めていないこともある。

- **秘密鍵**: 手元のパソコンにだけ置く。 **他人に渡したり、メールやチャットで送ったりしてはいけない** 。
- **公開鍵**: 接続先のサーバーに登録する。他人に見られても問題ない。


鍵を作る
----------------------------------------

手元のパソコンで ``ssh-keygen`` を実行する。

.. code-block:: console

    $ ssh-keygen -t ed25519
    Enter file in which to save the key (/Users/bob/.ssh/id_ed25519):    # そのまま Enter
    Enter passphrase (empty for no passphrase):                          # パスフレーズを入力

パスフレーズは、秘密鍵を守るためのパスワードである。
パソコンを紛失したときに秘密鍵を悪用されないよう、設定しておく。
``~/.ssh/id_ed25519`` (秘密鍵)と ``~/.ssh/id_ed25519.pub`` (公開鍵)ができる。


公開鍵を登録する
----------------------------------------

公開鍵を、サーバーの ``~/.ssh/authorized_keys`` に追記する。
パスワードでログインできるサーバーなら、 ``ssh-copy-id`` を使うと簡単である。

.. code-block:: console

    $ ssh-copy-id -i ~/.ssh/id_ed25519.pub bob@server.example.com

パスワードでのログインができないサーバーでは、公開鍵のファイル( ``.pub`` の方)を管理者に送って登録してもらう。
登録できたら、パスワードを聞かれずに(パスフレーズを設定した場合はパスフレーズを聞かれて)接続できる。
鍵のファイルの権限が緩すぎると鍵が使われないことに注意する(:doc:`06_permissions`)。


パスフレーズの入力を省く
----------------------------------------

パスフレーズを接続のたびに入力するのが面倒なときは、ssh-agent に鍵を覚えさせる。
macOS では、次の設定を ``~/.ssh/config`` に書いておくと、パスフレーズがキーチェーンに保存され、次からは入力しなくて済む。

.. code-block:: text

    Host *
        AddKeysToAgent yes
        UseKeychain yes
        IdentityFile ~/.ssh/id_ed25519

``UseKeychain`` は macOS の ssh だけの設定なので、同じ ``~/.ssh/config`` を Ubuntu で使うとエラーになる。
共通の設定ファイルにしたいときは、 ``Host *`` の行の前に ``IgnoreUnknown UseKeychain`` と書いておく。

Ubuntu のデスクトップ環境では、最初に入力したパスフレーズをログイン中は覚えておいてくれることが多い。


~/.ssh/config に接続先を登録する
========================================

接続先ごとの設定を ``~/.ssh/config`` に書いておくと、短い名前で接続できる。

.. code-block:: text

    Host server
        HostName server.example.com
        User bob
        IdentityFile ~/.ssh/id_ed25519

.. code-block:: console

    $ ssh server                   # ssh bob@server.example.com と同じ

この名前は、 ``scp`` や ``rsync`` でも使える。


踏み台サーバーを経由する
----------------------------------------

計算サーバーに直接接続できず、入口となるサーバー(踏み台、ゲートウェイ)を経由する必要がある場合は、 ``ProxyJump`` を使う。

.. code-block:: text

    Host gateway
        HostName gateway.example.com
        User bob

    Host server
        HostName server.internal
        User bob
        ProxyJump gateway

これで ``ssh server`` と入力するだけで、踏み台を経由して計算サーバーに接続できる。


ファイルを転送する
========================================

scp
----------------------------------------

``scp`` は、 ``cp`` と同じ感覚で、ネットワーク越しにファイルをコピーする。
リモートの場所は ``ホスト名:パス`` で指定する。

.. code-block:: console

    $ scp input.inp server:~/projects/test/                 # 手元からサーバーへ
    $ scp server:~/projects/test/output.log .               # サーバーから手元へ
    $ scp -r server:~/projects/test/analysis ./             # ディレクトリごと


rsync
----------------------------------------

``rsync`` は、コピー元とコピー先を比べて、 **違いがあるファイルだけ** を転送する。
大きなディレクトリを何度も同期したり、途中で切れた転送をやり直したりするのに向いている。

.. code-block:: console

    $ rsync -av server:~/projects/2026_test/ ~/backup/2026_test/

``-a`` は、ディレクトリの中身を再帰的に、権限や更新日時を保ったままコピーする指定、 ``-v`` は転送したファイルを表示する指定である。

.. warning::

    ``rsync`` では、コピー元の末尾の ``/`` の有無で結果が変わる。

    - ``rsync -av src/ dst/`` : ``src`` の **中身** を ``dst`` の中にコピーする。
    - ``rsync -av src dst/`` : ``src`` というディレクトリごと、 ``dst/src`` としてコピーする。

    慣れないうちは、 ``-n`` (実際には転送せず、何が転送されるかだけを表示する)を付けて確かめてから実行する。

.. code-block:: console

    $ rsync -avn server:~/projects/2026_test/ ~/backup/2026_test/     # まず確認
    $ rsync -av --exclude '*.tmp' server:~/projects/2026_test/ ~/backup/2026_test/

``--delete`` を付けると、コピー元にないファイルをコピー先から消して、完全に同じ状態にする。
コピー元とコピー先を逆に指定すると、大事なファイルが消えるので、使う前に必ず ``-n`` で確かめる。


接続が切れても作業を続ける: tmux
========================================

SSH の接続が切れると、そのシェルで実行していたコマンドも止まってしまう。
長い時間かかる作業(大きなファイルの転送や解析など)は、 ``tmux`` の中で実行すると、接続が切れても続けられる。
``tmux`` が入っていなければ、 ``sudo apt install tmux`` (Ubuntu)や ``brew install tmux`` (macOS)でインストールする(共有のサーバーでは管理者に相談する)。

.. code-block:: console

    $ tmux new -s work             # work という名前のセッションを始める
    $ ...                          # 長い作業を実行する
                                   # Ctrl-b を押してから d を押すと、セッションから離れる(作業は続く)
    $ tmux ls                      # 動いているセッションの一覧
    $ tmux attach -t work          # セッションに戻る

接続が切れたあとも、もう一度 SSH で接続して ``tmux attach`` すれば、作業の続きから再開できる。

なお、計算そのものは、 ``tmux`` ではなく Slurm のジョブとして投入するのが基本である(:doc:`10_jobs_slurm`)。
ジョブは SSH の接続とは関係なく実行される。


サーバー上の Jupyter を手元で使う
========================================

計算サーバー上で Jupyter を起動し、手元のブラウザから使いたいときは、SSH のポート転送を使う。

.. code-block:: console

    $ ssh -L 8888:localhost:8888 server        # 手元の 8888 番をサーバーの 8888 番につなぐ
    bob@server:~$ jupyter lab --no-browser --port 8888

サーバーに表示された ``http://localhost:8888/...`` で始まる URL を、手元のブラウザで開く。
ほかの人が同じ番号を使っていてつながらないときは、 ``8888`` を別の番号(例: ``8890`` )に変える。
