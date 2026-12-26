========================================
シェルスクリプト入門
========================================

同じ操作を何度も繰り返すときは、コマンドをファイルに書いておき、まとめて実行するとよい。
このファイルをシェルスクリプトとよぶ。
条件を変えた計算をまとめて準備・投入したり、多数の出力ファイルから結果を集めたりする作業は、スクリプトにすると速く、間違いも減る。
この章では、bash のスクリプトの基本と、計算でよく使う例を示す。
手元のシェルが zsh でも、スクリプトは bash で書いて bash で実行すればよい(:doc:`05_shell`)。


最初のスクリプト
========================================

次の内容を ``hello.sh`` という名前で保存する。

.. code-block:: bash

    #!/bin/bash
    # 最初のスクリプト
    echo "Hello, $USER"
    date

1行目の ``#!/bin/bash`` は、このファイルを bash で実行することを示す(シバンとよぶ)。
``#`` から行末まではコメントである。

実行のしかたは2通りある。

.. code-block:: console

    $ bash hello.sh                # bash に渡して実行する
    $ chmod u+x hello.sh           # 実行権限を付ければ
    $ ./hello.sh                   # 直接実行できる

実行権限については :doc:`06_permissions` を参照のこと。


安全のための設定
----------------------------------------

スクリプトの2行目には、次の1行を書いておくことを勧める。

.. code-block:: bash

    #!/bin/bash
    set -euo pipefail

.. csv-table::
    :header: "設定", "意味"
    :widths: 20, 55

    "``-e``", "コマンドが失敗したら、その時点でスクリプトを止める"
    "``-u``", "設定されていない変数を使ったら、エラーにして止める"
    "``-o pipefail``", "パイプの途中のコマンドが失敗したときも、失敗として扱う"

これがないと、途中で失敗してもスクリプトは先へ進んでしまう。
たとえば ``cd "$dir"`` に失敗したまま次の ``rm`` が実行されると、意図しない場所のファイルが消える。
``-u`` は、変数名の打ち間違い( ``$WORKDIR`` を ``$WORKDRI`` と書くなど)で空の値が使われる事故を防ぐ。


変数と引用符
========================================

.. code-block:: bash

    method="b3lyp"
    basis="631gd"
    dir="opt_${method}_${basis}"       # 変数名の区切りをはっきりさせるときは {} で囲む
    mkdir -p "$dir"

変数を使うときは、 **原則として** ``"$変数"`` **のように引用符で囲む** 。
囲まないと、値に空白や ``*`` が含まれていたときに、複数の単語に分かれたり、ワイルドカードとして展開されたりする。

計算の結果は ``$(( ))`` で求められる(整数のみ)。小数の計算には ``awk`` などを使う。

.. code-block:: bash

    n=8
    echo $(( n * 2 ))                  # 16


引数
----------------------------------------

スクリプトに渡した引数は、 ``$1`` 、 ``$2`` 、… で受け取れる。

.. csv-table::
    :header: "変数", "意味"
    :widths: 15, 50

    "``$1`` 、 ``$2`` 、…", "1番目、2番目、…の引数"
    "``$@``", "すべての引数(使うときは ``""$@""`` と囲む)"
    "``$#``", "引数の数"
    "``$?``", "直前のコマンドの終了状態(0 なら成功)"

.. code-block:: bash

    #!/bin/bash
    set -euo pipefail
    if [[ $# -ne 1 ]]; then
        echo "使い方: $0 計算ディレクトリ" >&2
        exit 1
    fi
    tail -n 5 "$1/output.log"


条件分岐
========================================

.. code-block:: bash

    if [[ -f output.log ]]; then
        echo "出力ファイルがある"
    elif [[ -d calc ]]; then
        echo "calc ディレクトリがある"
    else
        echo "どちらもない"
    fi

``[[ ]]`` の中で使える主な条件は次のとおりである。 ``[[`` の後と ``]]`` の前には空白が必要である。

.. csv-table::
    :header: "条件", "意味"
    :widths: 25, 50

    "``-f ファイル``", "ファイルが存在する"
    "``-d ディレクトリ``", "ディレクトリが存在する"
    "``-z 文字列``", "文字列が空である"
    "``A == B`` / ``A != B``", "文字列が等しい / 等しくない"
    "``A -eq B`` 、 ``-ne`` 、 ``-lt`` 、 ``-gt``", "整数が等しい、等しくない、より小さい、より大きい"
    "``! 条件``", "条件が成り立たない"

コマンドが成功したかどうかで分岐することもできる。

.. code-block:: bash

    if grep -q "SCF converged" output.log; then
        echo "収束した"
    fi

``grep -q`` は、何も表示せず、見つかったかどうかだけを終了状態で返す。


繰り返し
========================================

``for`` は、並べた値やファイルについて、順に同じ処理を行う。

.. code-block:: bash

    for basis in 631gd def2svp def2tzvp; do
        echo "$basis"
    done

    for f in calc/*/output.log; do     # ワイルドカードに一致するファイルについて
        echo "$f"
    done

    for i in {01..10}; do              # 01 から 10 まで
        echo "run_$i"
    done

ファイルの一覧を ``for f in $(ls)`` のように ``ls`` の出力から作るのは避ける。
名前に空白などが含まれると正しく扱えないので、ワイルドカードを使う。

ファイルを1行ずつ読むときは ``while read`` を使う。

.. code-block:: bash

    while read -r dir; do
        echo "$dir"
    done < list.txt


例: 条件を変えた計算をまとめて準備・投入する
==================================================

基底関数だけを変えた計算をまとめて行う例である。
まず、変える部分を ``@BASIS@`` という目印にした入力のひな形 ``input.template`` を用意する。

.. code-block:: text

    method = B3LYP
    basis  = @BASIS@
    ...

次のスクリプトで、基底関数ごとにディレクトリを作り、目印を置き換えた入力ファイルとジョブスクリプトをコピーして、ジョブを投入する。

.. code-block:: bash

    #!/bin/bash
    set -euo pipefail

    for basis in 6-31Gd def2-SVP def2-TZVP; do
        tag=$(echo "$basis" | tr -d '-' | tr 'A-Z' 'a-z')
        dir="sp_b3lyp_${tag}"
        if [[ -d "$dir" ]]; then
            echo "$dir はすでにあるので飛ばす" >&2
            continue
        fi
        mkdir "$dir"
        sed "s/@BASIS@/${basis}/" input.template > "$dir/input.inp"
        cp job.sh "$dir/"
        (cd "$dir" && sbatch job.sh)
    done

- ``tr`` で ``-`` を除き、小文字にして、ディレクトリ名を ``631gd`` 、 ``def2svp`` のような形にそろえる(:doc:`03_directory_management`)。
- ``sed "s/A/B/"`` は、各行の最初の ``A`` を ``B`` に置き換えて出力する。ここでは結果を ``>`` で新しいファイルに書き込んでいるので、 ``sed -i`` の OS による違い(:doc:`07_environment`)を気にしなくてよい。
- すでにあるディレクトリを飛ばすことで、うっかり2回実行しても、前の結果を上書きしない(:doc:`03_directory_management`)。
- ``( )`` の中の ``cd`` は、括弧の外には影響しない。ループの次の回は、元のディレクトリから始まる。

数が多いときは、Slurm のアレイジョブ(:doc:`10_jobs_slurm`)を使う方法もある。


例: 結果を集める
========================================

awk
----------------------------------------

``awk`` は、テキストを行ごとに読み、空白で区切られた列を取り出して処理するプログラムである。
``$1`` 、 ``$2`` 、… が1列目、2列目、…をあらわす(シェルの引数の ``$1`` とは別物である。 ``awk`` のプログラムは ``'`` で囲んで、シェルに解釈されないようにする)。

.. code-block:: console

    $ grep "Total energy" output.log
    Total energy = -1234.567800 a.u.
    $ grep "Total energy" output.log | awk '{print $4}'
    -1234.567800

小数の計算もできる。

.. code-block:: console

    $ echo "-1234.5678 -1234.5600" | awk '{printf "%.2f kcal/mol\n", ($1 - $2) * 627.5095}'
    -4.89 kcal/mol


収束しなかった計算を探す
----------------------------------------

.. code-block:: bash

    #!/bin/bash
    set -euo pipefail

    for log in calc/*/output.log; do
        if ! grep -q "SCF converged" "$log"; then
            echo "未収束: $log"
        fi
    done


全エネルギーを表にまとめる
----------------------------------------

各計算ディレクトリの名前と全エネルギーを、CSV ファイルにまとめる。
CSV にしておけば、表計算ソフトや Python で読み込んで、グラフを作ったり比較したりできる。

.. code-block:: bash

    #!/bin/bash
    set -euo pipefail

    echo "calc,energy" > energies.csv
    for log in calc/*/output.log; do
        name=$(basename "$(dirname "$log")")
        if ! grep -q "Total energy" "$log"; then
            echo "全エネルギーが見つからない: $log" >&2
            continue
        fi
        energy=$(grep "Total energy" "$log" | tail -n 1 | awk '{print $4}')
        echo "${name},${energy}" >> energies.csv
    done

- ``dirname`` はパスのディレクトリの部分を、 ``basename`` は最後の部分を取り出す。 ``calc/01_opt/output.log`` から ``01_opt`` が得られる。
- ``set -euo pipefail`` のもとでは、 ``grep`` が一致する行を見つけられないと失敗として扱われ、スクリプトが止まる。そのため、先に ``grep -q`` で確かめ、見つからない計算は警告を出して飛ばす。
- ``tail -n 1`` で、最後に出力された値(収束した値)を使う。


関数
========================================

何度も使う処理は、関数にまとめられる。

.. code-block:: bash

    check_converged() {
        local log="$1"
        grep -q "SCF converged" "$log"
    }

    if check_converged calc/01_opt/output.log; then
        echo "OK"
    fi

``local`` を付けた変数は、関数の中でだけ使われる。


スクリプトを書くときのこつ
========================================

- 最初は、 ``echo`` で実行されるはずのコマンドを表示するだけにして、意図どおりかを確かめてから、実際に実行するように書き換える。
- ファイルを消したり上書きしたりする処理は、特に慎重に確かめる。
- ``shellcheck`` (Ubuntu では ``sudo apt install shellcheck`` 、macOS では ``brew install shellcheck`` )を使うと、引用符の付け忘れなど、よくある誤りを指摘してくれる。
- よく使うスクリプトは、プロジェクトの ``scripts/`` に置き、Git で管理するとよい(:doc:`13_git`)。
