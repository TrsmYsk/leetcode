# step1 何も見ないで書く
## 二重ループで総当たり
- 時間計算量はO(n^2)、空間計算量はO(n)
- 制約よりnumsの最大要素数はn=10^4で、python3が1秒間で実行できる命令数は大雑把に100万~1000万ステップ。
- したがって、最悪ケースにおけるpythonでの実行時間の見積もりは1 - 10秒。時間はかかるが採用できないほど遅いわけではないので、二重ループを実装する。
- より時間計算量が小さい方法はすぐに思いつかないのでstep2の課題とする

# step2 他の参加者の議論を参考にコードを整える
https://discord.com/channels/1084280443945353267/1229085360403775569/1229955174446137344
https://discord.com/channels/1084280443945353267/1218823752243089408/1239214204742013009
- 手作業でやるときは総当たりでやらないよねという話。step1では検討のとき手作業でやるならどうするという考え方が抜けていた。

https://github.com/Mahiro-362/leetcode/pull/1#discussion_r1981011124
- ペアが見つからないときの処理をどうするかについて。step1では考えが及んでいなかった。
- 面接や仕事なら他の人と話して決めればいいが、とりあえず何か手を打っておくならValueError(https://docs.python.org/ja/3/builtins/exceptions.html#ValueError)をraiseしたい。

https://github.com/takumihara/leetcode/pull/1/changes#diff-0e987cffc3503d02426293fe621110aa1c7f49e3940742ac0e27bd758446c3eaR49
- hash mapを使う方法の例。私がarai60練習の管理に使っているスプレッドシートでは問題をカテゴリ分けしてないので、問題のカテゴリから期待されているアルゴリズム・データ構造を推測することができない。カテゴリ分けがあると練習の効果が上がるかどうかわからないので、しばらくはカテゴリ見ないで続ける。

https://github.com/Mahiro-3612/leetcode/pull/1/changes#diff-81c0c53cf7fcbd44f505125bd6eff321198e3c092c2de7cda1a7f1a5bae8863cR1
- sortとダブルポインタを使う方法。多人数のシフトで取り組むなら、この方法の方がハッシュマップより自然に感じる。

# step3 10分以内に3回連続ミスなく書く
- hash map法とsort & double pointer法を実装する。
- hash map: 5分59秒
- sort & dpointer: 8分54秒
