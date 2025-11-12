---
# Slidev frontmatter
theme: default
title: QQF25 Science Tokyo Day1
class: text-center font-sans
transition: slide-left
mdc: true
duration: 35min
colorSchema: dark
# 背景をグラデーション風に
background: linear-gradient(180deg, #0f1c47 0%, #1e2a78 100%)
---

# Qiskit Fall Fest 2025
## Science Tokyo　

<div 
  @click="$slidev.nav.next"
  class="mt-12 mx-auto py-3 px-6 w-100 rounded-lg shadow-lg text-white font-bold cursor-pointer
         relative overflow-hidden text-center transition-all duration-500
         hover:scale-[1.03] active:scale-[0.98]"
>
  <!-- 背景アニメーション -->
  <div class="absolute inset-0 bg-gradient-to-r from-purple-700 via-blue-500 to-cyan-400
              animate-gradient-move opacity-90 rounded-lg -z-10"></div>

  <!-- テキスト -->
  <span class="inline-flex items-center justify-center tracking-[0.3em] whitespace-nowrap">
  量子コンピューティングの世界へ
  <carbon:arrow-right class="inline w-8 h-6" />
</span>
</div>

<style>
  h1 {
  font-size: 3rem;
  background: linear-gradient(90deg, #8b5cf6, #3b82f6, #06b6d4);
  background-size: 200% 200%;
  animation: gradient-move 6s ease-in-out infinite;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
@keyframes gradient-move {
  0%   { background-position: 0% 50%; }
  50%  { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.animate-gradient-move {
  background-size: 200% 200%;
  animation: gradient-move 6s ease-in-out infinite;
}
</style>

<!--
The last comment block of each slide will be treated as slide notes. It will be visible and editable in Presenter Mode along with the slide. [Read more in the docs](https://sli.dev/guide/syntax.html#notes)
-->

---
transition: slide-left
---
# 運営メンバーの紹介
<div class="flex flex-col md:flex-row justify-center gap-6 mt-8">

  <!-- Card 1 -->
  <div class="relative w-64 h-80 overflow-hidden rounded-lg shadow-lg cursor-pointer group">
    <img src="/images/IMG_1947.png" 
         alt="Taiga" 
         class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
    <div class="absolute inset-0 bg-black bg-opacity-40 backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center text-center p-4">
      <div class="text-white">
        <h2 class="text-lg font-bold mb-1">鈴木泰雅</h2>
        <p class="text-sm text-white text-left whitespace-pre-line">
          理学院物理学系M1<br>
          専門：量子測定理論<br>
          2022年度　未踏ターゲット事業修了<br>
        </p>
      </div>
    </div>
  </div>

  <!-- Card 2 -->
  <div class="relative w-64 h-80 overflow-hidden rounded-lg shadow-lg cursor-pointer group">
    <img src="/images/IMG_5925.jpg" 
         alt="Alice" 
         class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
    <div class="absolute inset-0 bg-black bg-opacity-40 backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center text-center p-4">
      <div class="text-white">
        <h2 class="text-lg font-bold mb-1">長谷川駿</h2>
        <p class="text-sm">理学院物理学系M1</p>
      </div>
    </div>
  </div>

  <!-- Card 3 -->
  <div class="relative w-64 h-80 overflow-hidden rounded-lg shadow-lg cursor-pointer group">
    <img src="/images/IMG_3301.jpg" 
         alt="Bob" 
         class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
    <div class="absolute inset-0 bg-black bg-opacity-40 backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center text-center p-4">
      <div class="text-white">
        <h2 class="text-lg font-bold mb-1">松尾泰せい</h2>
        <p class="text-sm">Lab Coordinator</p>
      </div>
    </div>
  </div>
</div>

---
transition: fade-out
---
# サポーターの紹介


---
transition: fade-out
---
# 本イベントに関して

---
transition: fade-out
---
# 今，なぜ量子コンピューティング？

だからこそ本ワークショップでは，プログラミングの演習よりもむしろ理解に重点をおいている．

---
transition: fade-out
---
# 第一部 レクチャー
17:30~18:20
<div class="flex justify-center mt-12">
<div class="flex w-full max-w-3xl bg-#222222 rounded-lg overflow-hidden shadow-lg transition-all duration-300 hover:bg-#333333 cursor-pointer">
  
  <!-- 左：説明エリア -->
  <div class="flex flex-col justify-between p-6 flex-1">
    <div>
      <h3 class="text-xl font-bold text-white mb-2">古典ビットと量子ビット</h3>
      <p class="text-sm text-gray-300">
        量子ビットを古典ビットからスタートして視覚的に説明します．
        この章では，数式をできる限り使わないCircle Notationを使った説明を行います．
      </p>
      <p class="text-sm text-gray-400 mb-3">講師：鈴木泰雅</p>
    </div>
    <!-- 左下のボタン -->
    <button @click="$slidev.nav.next" class="mt-4 w-40 py-2 px-4 border-1 border-white-500 text-white-500
               bg-transparent hover:bg-white hover:text-black transition-colors duration-200">
               始める
    </button>
  </div>
  
  <!-- 右：写真 -->
  <div class="w-55 h-full">
    <img src="/images/IMG_1947.png" alt="Quantum" class="w-full h-full object-cover">
  </div>
</div>
</div>

---
transition: fade-out
layout: two-cols
---
# 目次
<Toc text-sm minDepth="1" maxDepth="2" columns="2" onlyCurrentTree="true"/>


---
transition: fade-out
---
# 古典ビット　
古典ビットが身近なものであることを意識する．

量子ビットを説明する前に我々が日々使っている古典的なビットを考えてみましょう．
> 量子ビットと区別するために，古典ビットと呼んでいますが，これは特に古典的だから劣っていると言うことではありません．

我々の使用しているコンピュータは0と1の文字列に対して以下の操作を行うことで処理を行っています．

操作の流れ：
<div class="border border-gray-500 p-6 bg-gray-900/60 text-gray-100 shadow-lg">
<ol class="list-decimal pl-6 space-y-3">
  <li><strong class="text-blue-400">(エンコード)</strong> 処理を行いたいものを0と1の文字列(古典ビット)で表す</li>
  <li><strong class="text-green-400">(計算)</strong> それらに対して計算を行う</li>
  <li><strong class="text-yellow-400">(デコード)</strong> その出力結果を人間が理解できる形に直す</li>
</ol>
</div>


---
transition: fade-out
level: 2
---
# 具体例1:10進数の計算
10進数と2進数との対応づけを行うことでより古典ビットを身近なものにする．

0と1の文字列と処理を行いたいものの対応関係として一番単純なのは10進数と古典ビットとの関係でしょう．
<br>実際に以下の例で，0と1の反転を行うことで+1の足し算ができることを確かめてみましょう！
<script setup>
import { ref, computed } from 'vue'

// --- ビット数を設定 (最大16を表現するには4ビットが必要) ---
const bitsCount = 4
const maxDecimalInput = 16 // 0から16までの入力

// --- reactive state ---
const decimalInput = ref(0) // 1. エンコード（10進数）の入力値
const modifiedBit = ref(0) // 2. 計算（1桁目ビット）の操作値

// --- 計算 ---

// 1. 入力された10進数を4ビットの2進数配列に変換
const initialBits = computed(() => {
    let idx = Math.min(Math.max(0, decimalInput.value), maxDecimalInput)
    const arr = Array.from({ length: bitsCount }, () => 0)
    for (let i = bitsCount - 1; i >= 0; --i) {
        arr[i] = idx % 2
        idx = Math.floor(idx / 2)
    }
    
    // 16が入力された場合（5ビット必要）は、4ビットで表現可能な最大値(15)の表現にリセット
    if (decimalInput.value === maxDecimalInput) {
        return [1, 1, 1, 1] // 15
    }

    return arr
})

// 2. 1桁目のみをmodifiedBitで上書きした最終的な2進数配列
const calculatedBits = computed(() => {
    // initialBitsをコピーし、最下位ビット (インデックス bitsCount - 1) を modifiedBit で置き換える
    const bits = [...initialBits.value]

    // 4ビットの場合、最右端がインデックス 3
    if (bits.length > 0) {
        bits[bitsCount - 1] = modifiedBit.value
    }
    return bits
})

// 3. 最終的な2進数配列を文字列として表示
const calculatedBitString = computed(() => calculatedBits.value.join(''))

// 4. 最終的な2進数配列を10進数に変換 (デコードの値となる)
const calculatedDecimal = computed(() => calculatedBits.value.reduce((acc, b) => acc * 2 + b, 0))

// --- 操作関数 ---

// 1. 10進数入力の更新
function updateDecimalInput(event) {
    let value = parseInt(event.target.value)
    if (isNaN(value)) value = 0
    decimalInput.value = Math.min(Math.max(0, value), maxDecimalInput) // 0〜16の範囲に制限
    
    // 入力が変わったとき、表示される2進数に応じて modifiedBit をリセット
    if (initialBits.value.length > 0) {
        modifiedBit.value = initialBits.value[bitsCount - 1]
    }
}

// 2. 1桁目ビットのトグル
function toggleLastBit() {
    modifiedBit.value = modifiedBit.value === 0 ? 1 : 0
}

// 3. 初期化 (ページロード時、またはリセット用)
function initialize() {
    decimalInput.value = 0
    modifiedBit.value = 0
}

// 初期実行
initialize()
</script>
<div class="flex flex-col md:flex-row items-start justify-center gap-10 mt-10 text-gray-100">
    <div class="p-6 border border-gray-600 bg-gray-900/70 shadow-lg w-72">
        <div class="text-lg font-semibold text-blue-400 mb-3">1: エンコード (10進数入力)</div>
        <div class="text-sm text-gray-400">0〜14の整数を入力してください:</div>
        <input
            type="number"
            :value="decimalInput"
            @input="updateDecimalInput"
            min="0"
            :max="maxDecimalInput"
            class="w-full mt-2 p-2 font-mono text-xl text-black bg-white border border-blue-400 rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        <div class="mt-4 border-t border-gray-700 pt-2 text-xs text-gray-500">
            入力値: {{ decimalInput }}
        </div>
    </div>
    <div class="p-6 border border-gray-600 bg-gray-900/70 shadow-lg w-72 flex flex-col items-center gap-4">
        <div class="text-lg font-semibold text-yellow-400">2: 計算 (2進数操作)</div>
        <div class="text-sm text-gray-400 mb-1 text-center">
            入力値{{ decimalInput }}を元にした2進数表示
        </div>
        <div class="flex gap-3">
            <div
                v-for="(b, i) in initialBits"
                :key="i"
                :class="[
                    'w-10 h-10 flex items-center justify-center font-mono text-lg font-semibold transition-all border border-gray-500 shadow rounded',
                    // 最下位ビット（1桁目）以外
                    i !== bitsCount - 1
                        ? (b ? 'bg-gray-700 text-white' : 'bg-gray-700 text-gray-400')
                        : (modifiedBit ? 'bg-white text-black' : 'bg-gray-500 text-white'),
                    i === bitsCount - 1 ? 'cursor-pointer ring-2 ring-yellow-400' : 'cursor-not-allowed'
                ]"
                @click="i === bitsCount - 1 && toggleLastBit()"
            >
                {{ i === bitsCount - 1 ? modifiedBit : b }}
            </div>
        </div>
        <div class="mt-4 border-t border-gray-700 pt-2 text-xs text-gray-500 text-center">
            最終的な2進数: **{{ calculatedBitString }}**
        </div>
    </div>
    <div class="p-6 border border-gray-600 bg-gray-900/70 shadow-lg w-72">
        <div class="text-lg font-semibold text-green-400 mb-3">3: デコード</div>
        <div class="text-sm text-gray-400">計算された2進数({{ calculatedBitString }})を10進数に変換:</div>
        <div class="font-mono text-2xl text-green-400 mt-1">{{ calculatedDecimal }}</div>
        <div class="mt-4 border-t border-gray-700 pt-2 text-xs text-gray-500">
            計算で0と1を操作すると<br />
            確かにエンコードの値が+1されることがわかります
        </div>
    </div>
</div>

---
transition: fade-out
level: 2
---
# 具体例２: 日常のものをエンコードできる
より別の具体例を出すことで古典ビットに馴染む．

数字などの抽象的な例ではなく，より具体的な例を考えます．
<div class="relative border border-gray-500 p-4 my-4 text-gray-100">
  <!-- 左上にタイトル -->
  <div class="absolute -top-3 left-3 text-lm text-gray-400">Ex</div>
  ここではコインを考えましょう．
コインは表と裏があります．それを以下のようにすることができます．

- 0: 表
- 1: 裏
</div>
<div class="relative border border-gray-500 p-4 my-4 text-gray-100">
  <!-- 左上にタイトル -->
  <div class="absolute -top-3 left-3 text-lm text-gray-400">Ex</div>
  ❤️♠️♦️♣️の4つを古典ビットで表すと，以下のようにすることができます．

- 00:❤️
- 01:♠️
- 10:♦️
- 11: ♣️
</div>

---
transition: fade-out
---
# 古典ビットの一般化させる

古典ビットに確率を導入することが直感的であることと，その数学的な記述を知る．

世の中にはより複雑な設定をエンコードさせることで古典ビットを一般化できます．
<div class="relative border border-gray-500 p-4 my-4 text-gray-100">
  <!-- 左上にタイトル -->
  <div class="absolute -top-3 left-3 text-lm text-gray-400">Ex</div>
  具体的に先ほどのコインを考えましょう．例えば，コインを振って，そこに蓋をするとどうしょうか？<br>
  1/2の確率で0(表)，1/2の確率で1(裏)ですね．
</div>

このように確率が混ざっている状態をエンコードしたのが一般化した古典ビットです．

もちろん，操作の流れは古典ビットと同じ枠組みです：
<div class="border border-gray-500 p-6 bg-gray-900/60 text-gray-100 shadow-lg">
<ol class="list-decimal pl-6 space-y-3">
  <li><strong class="text-blue-400">(エンコード)</strong> 確率的にある状態を一般化した古典ビットで表す</li>
  <li><strong class="text-green-400">(計算)</strong> それらに対して計算を行う</li>
  <li><strong class="text-yellow-400">(デコード)</strong> 測定を行い，その出力結果を人間が理解できる形に直す</li>
</ol>
</div>

---
transition: fade-out
level: 2
---
# エンコードの表現(数学1){.text-blue-400}
古典ビットに確率を導入した際の数学的な記述を知る．

0となる確率が$p_0$，1となる確率が$p_1$と表記することにします．
> コインの場合は$p_0=1/2,p_1=1/2$ですね．

この状態を表すために
$$\small
\begin{bmatrix}
p_0 \\ p_1
\end{bmatrix}
\quad
\begin{array}{l}
\leftarrow 0に対応する確率\\
\leftarrow 1に対応する確率
\end{array}
$$

と例の成分の要素として表します．これだとどの列がどのビットに対応するかが見分けづらいので，
と表記すると以下のように表記できて何がどんな確率を取っているか見やすくなりました．
$$\small
\begin{bmatrix}
1 \\ 0
\end{bmatrix}=\ket{0},\quad
\begin{bmatrix}
1 \\ 0
\end{bmatrix}=\ket{1}
,\qquad \begin{bmatrix}
p_0 \\ p_1
\end{bmatrix}
= p_0 \ket{0}+ p_1\ket{1}
$$
---
transition: fade-out
level: 2
---
# エンコードの表現(数学2){.text-blue-400}
古典ビットに確率を導入した際の数学的な記述を知る．

n個の古典ビットがあるとき，$000,001,\ldots$などの$2^n$個のビット列が考えれます．なお，n個の古典ビットを使った系をnビット系だったり，n古典ビット系と呼ぶことにします．
<br>
それぞれのビットに対応する確率を$p_{ビット列}$と表記します．
> コインを2枚投げた場合は$p_{00}=1/4,p_{01}=1/4,p_{10}=1/4,p_{11}=1/4$ですね．

そこで，先ほどと同様にして，
$$\small
\begin{bmatrix}
p_{00\ldots 00}\\
p_{00\ldots 01}\\
\vdots\\
\end{bmatrix}
\quad
\begin{array}{l}
\leftarrow 00\ldots 00 に対応する確率\\
\leftarrow 00\ldots 01 に対応する確率\\
\leftarrow \cdots に対応する確率 \\
\end{array}
$$

のようにベクトルの成分にそれぞれに対応する確率を並べます．先ほどと同様にして，表記を簡略化します．
$$\small
\begin{bmatrix}
1\\
0\\
\vdots\\
\end{bmatrix}= \ket{00\ldots 00},\quad \begin{bmatrix}
0\\
1\\
\vdots\\
\end{bmatrix}= \ket{00\ldots 01}
,\qquad
\begin{bmatrix}
p_{00\ldots 00}\\
p_{00\ldots 01}\\
\vdots\\
\end{bmatrix}= p_{00\ldots 00} \ket{00\ldots 00}+ p_{00\ldots 01}\ket{00\ldots 01}+\cdots
$$
---
transition: fade-out
level: 2
---
# エンコードの表現(可視化){.text-blue-400}
Circle notationを知る

しかしなんだかんだ言って，ベクトルで状態を表すと直感的ではなくなります．そこで，nビットに対して
- $2^n$個の半径1の円を書く
- それぞれの円の内部に，それぞれの円の半径の二乗に対応する面積を持つ小さい円を書く

というルールで状態を円で可視化してみましょう．以下は1ビットの例です．<br>確率の合計は1なので，円の半径の2乗が確率に対応し，円の面積は確率に比例します．<br>なおこれらの円を今後，Circle Notationと呼びます．

<div class="flex flex-col items-center mt-10 gap-8 select-none text-white">
  <!-- メイン行 -->
  <div class="flex gap-0 items-start">
    <!-- === 左の円とスライダー === -->
    <div class="flex flex-col items-center gap-0">
      <!-- 円2つ -->
      <div class="flex gap-20 items-center">
        <!-- 左の円 -->
        <div class="flex flex-col items-center gap-0">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative rounded-full border-2 border-white/60 bg-transparent"
          >
            <!-- 内側の青い円 -->
            <div
              class="absolute rounded-full bg-blue-500/40 transition-all duration-100"
              :style="{
                width: `${r1 * 2}px`,
                height: `${r1 * 2}px`,
                left: '50%',
                top: '50%',
                transform: 'translate(-50%, -50%)',
              }"
            ></div>
          </div>
          <p class="text-sm text-gray-300">0</p>
        </div>
        <!-- 右の円 -->
        <div class="flex flex-col items-center gap-0">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative rounded-full border-2 border-white/60 bg-transparent"
          >
            <!-- 内側の緑の円 -->
            <div
              class="absolute rounded-full bg-green-500/40 transition-all duration-100"
              :style="{
                width: `${r2 * 2}px`,
                height: `${r2 * 2}px`,
                left: '50%',
                top: '50%',
                transform: 'translate(-50%, -50%)',
              }"
            ></div>
          </div>
          <p class="text-sm text-gray-300">1</p>
        </div>
      </div>
      <!-- スライダー -->
      <div class="flex gap-16 mt-0">
        <div class="flex flex-col gap-0 w-30">
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">確率 p₁={{ ((r1 / R)**2) .toFixed(2) }}</span>
            <input type="range" :min="0" :max="R" step="1" v-model.number="r1" @input="updateR2FromR1" class="accent-blue-400" />
          </label>
        </div>
        <div class="flex flex-col gap-0 w-30">
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">確率 p₂={{ ((r2 / R)**2).toFixed(2)  }}</span>
            <input type="range" :min="0" :max="R" step="1" v-model.number="r2" @input="updateR1FromR2" class="accent-green-400" />
          </label>
        </div>
      </div>
    </div>
    <!-- === 右側：数式っぽいリアルタイム表示 === -->
    <div class="flex flex-col items-start mt-0 ml-10 gap-3">
      <!-- --- 数学的な表記 --- -->
      <div class="relative border border-gray-500 rounded-xl px-6 py-4 bg-black/50 shadow-lg w-[320px]">
        <div class="absolute -top-3 left-4 bg-black px-2 text-gray-300 text-sm">
          数学的な表記
        </div>
        <p class="text-gray-200 text-base font-mono leading-relaxed mb-4">
          <span class="text-blue-400">{{ ((r1 / R)**2) .toFixed(2) }}</span>|0⟩＋<span class="text-green-400">{{ ((r2 / R)**2).toFixed(2) }}</span>|1⟩
        </p>
      </div>
      <!-- --- 一般の表記 --- -->
      <div class="relative border border-gray-500 rounded-xl px-6 py-4 bg-black/50 shadow-lg w-[320px]">
        <div class="absolute -top-3 left-4 bg-black px-2 text-gray-300 text-sm">
          一般の表記
        </div>
        <p class="text-gray-300 text-base font-mono leading-relaxed">
          <span class="text-blue-400">p₁</span>|0⟩＋<span class="text-green-400">p₂</span>|1⟩
        </p>
      </div>
    </div>
  </div>
</div>

<script setup>
import { ref } from 'vue'

const R = 40
const r1 = ref(R / Math.sqrt(2))
const r2 = ref(R / Math.sqrt(2))
const angleDeg1 = ref(0)
const angleDeg2 = ref(90)

function updateR2FromR1() {
  r2.value = Math.sqrt(Math.max(R ** 2 - r1.value ** 2, 0))
}
function updateR1FromR2() {
  r1.value = Math.sqrt(Math.max(R ** 2 - r2.value ** 2, 0))
}
</script>

<style>
input[type='range'] {
  cursor: pointer;
}
</style>
---
transition: fade-out
level: 2
---
# 計算の方法 {.text-green-400}
一般化した古典ビットに対する計算とは何かを理解する

計算を行うとは，ベクトルからベクトルへ移行させること$\Longrightarrow$行列を作用させること<br>
n古典ビット系を考えると，ベクトルの成分は全てで$2^n$個あるため，行列は$2^n\times 2^n$の行列となります．
$$\small
\underbrace{
\begin{bmatrix}
\cdots & \cdots & \cdots\\
\vdots & \vdots& \vdots\\
\cdots & \cdots & \cdots\\
\end{bmatrix}}_{2^n\times 2^nの行列}
\underbrace{
\begin{bmatrix}
p_{00\ldots 00}\\
p_{00\ldots 01}\\
\vdots\\
\end{bmatrix}}_{計算前の状態}
=
\underbrace{
\begin{bmatrix}
p_{00\ldots 00}'\\
p_{00\ldots 01}'\\
\vdots\\
\end{bmatrix}}_{計算後の状態}
$$

ただし，計算後の確率の合計が1であることからこの$2^n\times 2^n$の行列は
- 全ての成分が非負の実数
- 行列の全ての列の合計がそれぞれ1

となる性質を持つ行列に限定されます．(確率行列と呼ばれています．)

> 今回は量子ビットが主役なので一般的な古典ビットの計算の説明はこの程度に留めます．

---
transition: fade-out
level: 2
---
# デコードの方法(測定) {.text-yellow-400}
一般化した古典ビットでの測定を理解する．<br>

測定を行うと，n古典ビット系では$2^n$ビットのうちどれかのビットにそれぞれの確率で遷移する．<br>
以下は1古典ビット系の例．観測される頻度は$p_0,p_1$に比例するため，頻度は円の面積に比例する．

<script setup>
import { ref, computed } from 'vue'

const R = 40
const r1 = ref(R / Math.sqrt(2))
const r2 = ref(R / Math.sqrt(2))

function updateR2FromR1() {
  r2.value = Math.sqrt(Math.max(R ** 2 - r1.value ** 2, 0))
}
function updateR1FromR2() {
  r1.value = Math.sqrt(Math.max(R ** 2 - r2.value ** 2, 0))
}

const p1 = computed(() => ((r1.value / R) ** 2).toFixed(2))
const p2 = computed(() => ((r2.value / R) ** 2).toFixed(2))
</script>

<div class="flex flex-col items-center mt-10 gap-8 select-none text-white">
  <div class="flex flex-col md:flex-row gap-16 items-start">
    <!-- 左側：状態遷移 + スライダー -->
    <div class="flex flex-col items-center justify-center gap-10">
      <!-- 状態遷移 -->
      <div class="flex items-center justify-center gap-3">
        <span>p₀|0⟩ + p₁|1⟩</span>
        <span class="text-gray-400">⟶</span>
        <div class="flex flex-col border-l border-gray-600 pl-3">
          <span>|0⟩　
            <span class="text-gray-400">確率</span>
            <span class="text-blue-400">{{ p1 }}</span>
          </span>
          <span>|1⟩　
            <span class="text-gray-400">確率</span>
            <span class="text-green-400">{{ p2 }}</span>
          </span>
        </div>
      </div>
      <!-- スライダー -->
      <div class="flex gap-16 mt-0">
        <div class="flex flex-col gap-0 w-30">
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">p₁={{ p1 }}</span>
            <input
              type="range"
              :min="0"
              :max="R"
              step="1"
              v-model.number="r1"
              @input="updateR2FromR1"
              class="accent-blue-400"
            />
          </label>
        </div>
        <div class="flex flex-col gap-0 w-30">
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">p₂={{ p2 }}</span>
            <input
              type="range"
              :min="0"
              :max="R"
              step="1"
              v-model.number="r2"
              @input="updateR1FromR2"
              class="accent-green-400"
            />
          </label>
        </div>
      </div>
    </div>
    <!-- 右側：確率可視化 -->
    <div class="flex flex-col items-center gap-6">
      <!-- ヒストグラム -->
      <div class="relative w-[200px] h-[150px] bg-transparent">
        <div class="absolute left-0 bottom-0 w-full h-[2px] bg-gray-500"></div>
        <div class="absolute left-0 top-0 h-full w-[2px] bg-gray-500"></div>
        <div class="absolute top-0 left-3 text-sm text-gray-400">頻度</div>
        <div
          class="absolute bottom-0 bg-blue-400/60 transition-all duration-300"
          :style="{ left: '30px', width: '50px', height: `${(r1 / R) ** 2 * 120}px` }"
        ></div>
        <div
          class="absolute bottom-0 bg-green-400/60 transition-all duration-300"
          :style="{ left: '120px', width: '50px', height: `${(r2 / R) ** 2 * 120}px` }"
        ></div>
        <div class="absolute bottom-[-20px] left-[52px] text-sm text-gray-300">0</div>
        <div class="absolute bottom-[-20px] left-[142px] text-sm text-gray-300">1</div>
      </div>
      <!-- 円 -->
      <div class="flex gap-20 items-center">
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative rounded-full border-2 border-white/60 bg-transparent"
          >
            <div
              class="absolute rounded-full bg-blue-500/40 transition-all duration-100"
              :style="{
                width: `${r1 * 2}px`,
                height: `${r1 * 2}px`,
                left: '50%',
                top: '50%',
                transform: 'translate(-50%, -50%)'
              }"
            ></div>
          </div>
          <p class="text-sm text-gray-300 mt-1">0</p>
        </div>
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative rounded-full border-2 border-white/60 bg-transparent"
          >
            <div
              class="absolute rounded-full bg-green-500/40 transition-all duration-100"
              :style="{
                width: `${r2 * 2}px`,
                height: `${r2 * 2}px`,
                left: '50%',
                top: '50%',
                transform: 'translate(-50%, -50%)'
              }"
            ></div>
          </div>
          <p class="text-sm text-gray-300 mt-1">1</p>
        </div>
      </div>
    </div>
  </div>
</div>

<style>
input[type='range'] {
  cursor: pointer;
}
</style>

---
transition: fade-out
---

<div 
  @click="$slidev.nav.next" 
  class="mt-12 mx-auto py-3 px-6 w-80 rounded-lg shadow-lg text-white font-bold cursor-pointer
         relative overflow-hidden text-center transition-all duration-500
         hover:scale-[1.03] active:scale-[0.98]"
>
  <!-- 背景アニメーション -->
  <div class="absolute inset-0 bg-gradient-to-r from-purple-700 via-blue-500 to-cyan-400
              animate-gradient-move opacity-90 rounded-lg -z-10"></div>

  <!-- テキスト -->
  <span class="inline-flex items-center justify-center tracking-[0.2em] whitespace-nowrap">
    古典ビット
    <carbon:arrow-right class="inline w-6 h-5 ml-2" />
  </span>
</div>

<style>
.animate-gradient-move {
  background-size: 200% 200%;
  animation: gradient-move 6s ease-in-out infinite;
}
@keyframes gradient-move {
  0%   { background-position: 0% 50%; }
  50%  { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}
</style>

---
transition: fade-out
---
# 量子ビット
量子ビットが非直感的であるが，一般的な古典ビットとの関連性があることを知る

ミクロな物質の系では量子力学と呼ばれる体系が支配的になります．そこでは非直感的な振る舞いをしており，量子コンピューティングとはそれらの非直感的な状態をエンコードさせることで，従来の一般化した古典ビットと違った枠組みで操作を行うものです．
<div class="relative border border-gray-500 p-4 my-4 text-gray-100">
  <!-- 左上にタイトル -->
  <div class="absolute -top-3 left-3 text-lm text-purple">Warning</div>
  <div class="text-sm">
  コインを振って蓋を被せるような具体例を考えることは難しいです．(もちろん，量子力学をすでに一度学んだことがある方なら具体例で考えることができますが)
  ただし，量子コンピューティングを操作的に理解すると言う点においてはとりあえずは量子力学の具体例がわからなくても問題ありません．(本ワークショップは操作主義的な理解を目指しています．)
  </div>
</div>

操作の流れは一般化した古典ビットと同じ枠組みです：
<div class="border border-gray-500 p-6 bg-gray-900/60 text-gray-100 shadow-lg">
<ol class="list-decimal pl-6 space-y-3">
  <li><strong class="text-blue-400">(エンコード)</strong> 非直感な状態をベクトルや円を使って表す</li>
  <li><strong class="text-green-400">(計算)</strong> それらに対して行列を作用させて計算を行う</li>
  <li><strong class="text-yellow-400">(デコード)</strong> 測定を行い，その出力結果を人間が理解できる形に直す</li>
</ol>
</div>

---
transition: fade-out
level: 2
---
# エンコードの表現(可視化1){.text-blue-400}
説明の都合上，数学よりも先に，視覚的に理解してもらいます．

量子ビットとは，操作主義的にいうと，古典ビットに位相と呼ばれるパラメーターが導入されただけです．
<script setup>
import { ref } from 'vue'

const R = 60

// === 古典ビット ===
const rClassical1 = ref(R / Math.sqrt(2))
const rClassical2 = ref(R / Math.sqrt(2))
function updateR2FromR1() {
  rClassical2.value = Math.sqrt(Math.max(R ** 2 - rClassical1.value ** 2, 0))
}
function updateR1FromR2() {
  rClassical1.value = Math.sqrt(Math.max(R ** 2 - rClassical2.value ** 2, 0))
}

// === 量子ビット ===
const rQuantum1 = ref(R / Math.sqrt(2))
const rQuantum2 = ref(R / Math.sqrt(2))
const angle1 = ref(0)
const angle2 = ref(90)
function updateRQ2FromRQ1() {
  rQuantum2.value = Math.sqrt(Math.max(R ** 2 - rQuantum1.value ** 2, 0))
}
function updateRQ1FromRQ2() {
  rQuantum1.value = Math.sqrt(Math.max(R ** 2 - rQuantum2.value ** 2, 0))
}
</script>

  <div class="flex justify-center items-start gap-16 mt-0 text-white select-none">
    <!-- === 左側：古典ビット === -->
    <div class="flex flex-col items-center border border-gray-600 rounded-2xl p-6 bg-black/40 shadow-lg">
      <p class="text-lg font-semibold mb-6">一般化した古典ビット</p>
      <div class="flex gap-16 items-center">
        <!-- 0 の円 -->
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative flex items-center justify-center rounded-full border-2 border-white/60"
          >
            <div
              class="rounded-full bg-blue-500/40 transition-all duration-200"
              :style="{ width: `${rClassical1 * 2}px`, height: `${rClassical1 * 2}px` }"
            ></div>
          </div>
          <p class="mt-2 text-gray-300">0</p>
        </div>
        <!-- 1 の円 -->
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative flex items-center justify-center rounded-full border-2 border-white/60"
          >
            <div
              class="rounded-full bg-green-500/40 transition-all duration-200"
              :style="{ width: `${rClassical2 * 2}px`, height: `${rClassical2 * 2}px` }"
            ></div>
          </div>
          <p class="mt-2 text-gray-300">1</p>
        </div>
      </div>
      <!-- スライダー -->
      <div class="flex gap-12 mt-6">
        <div class="flex flex-col items-center">
          <input type="range" :min="0" :max="R" v-model.number="rClassical1" @input="updateR2FromR1" class="accent-blue-400 w-32" />
        </div>
        <div class="flex flex-col items-center">
          <input type="range" :min="0" :max="R" v-model.number="rClassical2" @input="updateR1FromR2" class="accent-green-400 w-32" />
        </div>
      </div>
    </div>
    <!-- === 右側：量子ビット === -->
    <div class="flex flex-col items-center border border-gray-600 rounded-2xl p-6 bg-black/40 shadow-lg">
      <p class="text-lg font-semibold mb-6">量子ビット</p>
      <div class="flex gap-16 items-center">
        <!-- |0> -->
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative flex items-center justify-center rounded-full border-2 border-white/60"
          >
            <div
                class="absolute bg-white w-[2px]"
                :style="{
                  width: '2px',
                  height: `${R}px`,
                  transform: `rotate(${-angle1}deg) translateY(-${R/2}px)`,
                }"
              ></div>
            <div
              class="rounded-full bg-blue-500/40 transition-all duration-200"
              :style="{ width: `${rQuantum1 * 2}px`, height: `${rQuantum1 * 2}px` }"
            ></div>
          </div>
          <p class="mt-2 text-gray-300">0</p>
        </div>
        <!-- |1> -->
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative flex items-center justify-center rounded-full border-2 border-white/60"
          >
            <div
              class="absolute bg-white w-[2px]"
              :style="{
                  width: '2px',
                  height: `${R}px`,
                  transform: `rotate(${-angle2}deg) translateY(-${R/2}px)`,
                }"
            ></div>
            <div
              class="rounded-full bg-green-500/40 transition-all duration-200"
              :style="{ width: `${rQuantum2 * 2}px`, height: `${rQuantum2 * 2}px` }"
            ></div>
          </div>
          <p class="mt-2 text-gray-300">1</p>
        </div>
      </div>
      <!-- スライダー -->
      <div class="flex gap-8 mt-6">
        <div class="flex flex-col items-center">
          <input type="range" :min="0" :max="R" v-model.number="rQuantum1" @input="updateRQ2FromRQ1" class="accent-blue-400 w-28" />
          <input type="range" :min="0" :max="360" v-model.number="angle1" class="mt-1 w-28 accent-white" />
        </div>
        <div class="flex flex-col items-center">
          <input type="range" :min="0" :max="R" v-model.number="rQuantum2" @input="updateRQ1FromRQ2" class="accent-green-400 w-28" />
          <input type="range" :min="0" :max="360" v-model.number="angle2" class="mt-1 w-28 accent-white" />
        </div>
      </div>
    </div>
  </div>

<style scoped>
input[type='range'] {
  cursor: pointer;
}
</style>


---
transition: fade-out
level: 2
---
# エンコードの表現(可視化2){.text-blue-400}
量子ビットの規則を知る．

ただし，位相の導入には以下の二つのルールがある．
<script setup>
import { ref, watch } from 'vue'

const R = 60

// === 古典ビット ===
const rClassical1 = ref(R / Math.sqrt(2))
const rClassical2 = ref(R / Math.sqrt(2))
const angleC1 = ref(0)
const angleC2 = ref(90)
function updateR2FromR1() {
  rClassical2.value = Math.sqrt(Math.max(R ** 2 - rClassical1.value ** 2, 0))
}
function updateR1FromR2() {
  rClassical1.value = Math.sqrt(Math.max(R ** 2 - rClassical2.value ** 2, 0))
}

// === 量子ビット ===
const rQuantum1 = ref(R / Math.sqrt(2))
const rQuantum2 = ref(R / Math.sqrt(2))
const angle1 = ref(0)
const angle2 = ref(90)
const lastInteraction = ref(Date.now())

function updateRQ2FromRQ1() {
  rQuantum2.value = Math.sqrt(Math.max(R ** 2 - rQuantum1.value ** 2, 0))
}
function updateRQ1FromRQ2() {
  rQuantum1.value = Math.sqrt(Math.max(R ** 2 - rQuantum2.value ** 2, 0))
}

// 相対位相保持しながらangle1を0に戻す
function relaxAngles() {
  const now = Date.now()
  if (now - lastInteraction.value > 3000) { // 3秒操作なし
    const startAngle1 = angle1.value
    const relative = angle2.value - angle1.value
    const duration = 1000 // 1秒かけて戻す
    const startTime = performance.now()

    function animate(time) {
      const t = Math.min((time - startTime) / duration, 1)
      const eased = t * (2 - t) // イージング（スムーズに）
      angle1.value = startAngle1 * (1 - eased)
      angle2.value = angle1.value + relative
      if (t < 1) {
        requestAnimationFrame(animate)
      } else {
        angle1.value = 0
        angle2.value = relative
      }
    }

    requestAnimationFrame(animate)
  }
}

// 定期的に監視
setInterval(relaxAngles, 500)
function onAngleInput() {
  lastInteraction.value = Date.now()
}
</script>

<div class="flex justify-center items-start gap-16 mt-10 text-white select-none">
  <!-- === 左側：古典ビット === -->
  <div class="flex flex-col items-center border border-gray-600 rounded-2xl p-6 bg-black/40 shadow-lg">
    <p class="text-lg font-semibold mb-6">円の半径が0になったら位相は書かない</p>
    <div class="flex gap-16 items-center">
      <!-- 0 の円 -->
      <div class="flex flex-col items-center">
        <div
          :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
          class="relative flex items-center justify-center rounded-full border-2 border-white/60"
        >
          <div
            v-if="rClassical1 > 0"
            class="absolute bg-white"
            :style="{
              width: '2px',
              height: `${R}px`,
              transform: `rotate(${-angleC1}deg) translateY(-${R/2}px)`,
            }"
          ></div>
          <div
            class="rounded-full bg-blue-500/40 transition-all duration-200"
            :style="{ width: `${rClassical1 * 2}px`, height: `${rClassical1 * 2}px` }"
          ></div>
        </div>
        <p class="mt-2 text-gray-300">0</p>
      </div>
      <!-- 1 の円 -->
      <div class="flex flex-col items-center">
        <div
          :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
          class="relative flex items-center justify-center rounded-full border-2 border-white/60"
        >
          <div
            v-if="rClassical2 > 0"
            class="absolute bg-white"
            :style="{
              width: '2px',
              height: `${R}px`,
              transform: `rotate(${-angleC2}deg) translateY(-${R/2}px)`,
            }"
          ></div>
          <div
            class="rounded-full bg-green-500/40 transition-all duration-200"
            :style="{ width: `${rClassical2 * 2}px`, height: `${rClassical2 * 2}px` }"
          ></div>
        </div>
        <p class="mt-2 text-gray-300">1</p>
      </div>
    </div>
    <!-- スライダー -->
    <div class="flex gap-8 mt-6">
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rClassical1" @input="updateR2FromR1" class="accent-blue-400 w-28" />
        <input type="range" :min="0" :max="360" v-model.number="angleC1" class="mt-1 w-28 accent-white" />
      </div>
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rClassical2" @input="updateR1FromR2" class="accent-green-400 w-28" />
        <input type="range" :min="0" :max="360" v-model.number="angleC2" class="mt-1 w-28 accent-white" />
      </div>
    </div>
  </div>

  <!-- === 右側：量子ビット === -->
  <div class="flex flex-col items-center border border-gray-600 rounded-2xl p-6 bg-black/40 shadow-lg">
    <p class="text-lg font-semibold mb-6">一番左の円の位相は常に0にする</p>
    <div class="flex gap-16 items-center">
      <!-- |0> -->
      <div class="flex flex-col items-center">
        <div
          :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
          class="relative flex items-center justify-center rounded-full border-2 border-white/60"
        >
          <div
            v-if="rQuantum1 > 0"
            class="absolute bg-white"
            :style="{
              width: '2px',
              height: `${R}px`,
              transform: `rotate(${-angle1}deg) translateY(-${R/2}px)`,
            }"
          ></div>
          <div
            class="rounded-full bg-blue-500/40 transition-all duration-200"
            :style="{ width: `${rQuantum1 * 2}px`, height: `${rQuantum1 * 2}px` }"
          ></div>
        </div>
        <p class="mt-2 text-gray-300">0</p>
      </div>
      <!-- |1> -->
      <div class="flex flex-col items-center">
        <div
          :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
          class="relative flex items-center justify-center rounded-full border-2 border-white/60"
        >
          <div
            v-if="rQuantum2 > 0"
            class="absolute bg-white"
            :style="{
              width: '2px',
              height: `${R}px`,
              transform: `rotate(${-angle2}deg) translateY(-${R/2}px)`,
            }"
          ></div>
          <div
            class="rounded-full bg-green-500/40 transition-all duration-200"
            :style="{ width: `${rQuantum2 * 2}px`, height: `${rQuantum2 * 2}px` }"
          ></div>
        </div>
        <p class="mt-2 text-gray-300">1</p>
      </div>
    </div>
    <!-- スライダー -->
    <div class="flex gap-8 mt-6">
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rQuantum1" @input="updateRQ2FromRQ1" class="accent-blue-400 w-28" />
        <input type="range" :min="0" :max="360" v-model.number="angle1" @input="onAngleInput" class="mt-1 w-28 accent-white" />
      </div>
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rQuantum2" @input="updateRQ1FromRQ2" class="accent-green-400 w-28" />
        <input type="range" :min="0" :max="360" v-model.number="angle2" @input="onAngleInput" class="mt-1 w-28 accent-white" />
      </div>
    </div>
  </div>
</div>

---
transition: fade-out
level: 2
---

# エンコードの表現(数学){.text-blue-400}
古典ビットのベクトル表記との違いを説明する．

位相と呼ばれるパラメーターを導入したこともあり，量子ビットのベクトルの表記方法を一般的な古典ビットから多少変更します．

変更点は二つです．
- 各成分はCircle Notationの円の半径の二乗ではなく，円の半径を書く
- 位相を複素数の偏角で導入する．

$$\small
\begin{aligned}
&(古典ビット):
\begin{bmatrix}
r_0^2\\
r_1^2
\end{bmatrix}=r_1^2\ket{0}+r_1^2\ket{1},\quad r_0^2+r_1^2=1 \\
&(量子ビット):
\begin{bmatrix}
r_0 \cdot \exp(-i\theta_0)\\
r_1 \cdot \exp(-i\theta_1)
\end{bmatrix}=r_0 \cdot \exp(i\theta_0)\ket{0}+r_1 \cdot \exp(i\theta_1)\ket{1},\quad r_0^2+r_1^2=1 
\end{aligned}
$$

と表記します．
> 実は密度行列と呼ばれるより一般的な表記方法もあるのですが，今回は触れません．

---
transition: fade-out
level: 2
---
# 計算の方法 {.text-green-400}
結局は古典と同じであることを説明する

古典ビットと同様に計算を行うとは，ベクトルからベクトルへ移行させること$\Longrightarrow$行列を作用させること<br>
n古典ビット系を考えると，ベクトルの成分は全てで$2^n$個あるため，行列は$2^n\times 2^n$の行列となります．
$$\small
\underbrace{
\begin{bmatrix}
\cdots & \cdots & \cdots\\
\vdots & \vdots& \vdots\\
\cdots & \cdots & \cdots\\
\end{bmatrix}}_{2^n\times 2^nの行列}
\underbrace{
\begin{bmatrix}
p_{00\ldots 00}\\
p_{00\ldots 01}\\
\vdots\\
\end{bmatrix}}_{計算前の状態}
=
\underbrace{
\begin{bmatrix}
p_{00\ldots 00}'\\
p_{00\ldots 01}'\\
\vdots\\
\end{bmatrix}}_{計算後の状態}
$$

ただし，行列で写した後のベクトルは，実部の二乗の和が1である必要であることから，この$2^n\times 2^n$の行列は
- 全ての成分は複素数
- $U$を行列とすると，$U^\dagger U$が単位行列になる

となる性質を持つ行列に限定されます．(ユニタリ行列と呼ばれています．)

> 第二部にて，重要なユニタリ行列を見ていきます．

---
transition: fade-out
level: 2
---
# デコードの方法(測定) {.text-yellow-400}
Circle Notationの意図を理解する．

> 古典ビットにおいてCircle Notationの円の半径の二乗は確率に対応し，円の面積は確率に比例するものでした．<br>

量子ビットも同じく，半径の二乗は確率に対応し，円の面積は確率に比例し，各ビットに状態が遷移します．<br>
しかし位相は測定結果に現れません．(よって，位相に対して操作を行い最終的に振幅を調整することが重要です．)

<script setup>
import { ref, computed } from 'vue'

const R = 40
const r1 = ref(R / Math.sqrt(2))
const r2 = ref(R / Math.sqrt(2))

// 位相（ラジアン）
const phi1 = ref(0)
const phi2 = ref(0)

function updateR2FromR1() {
  r2.value = Math.sqrt(Math.max(R ** 2 - r1.value ** 2, 0))
}
function updateR1FromR2() {
  r1.value = Math.sqrt(Math.max(R ** 2 - r2.value ** 2, 0))
}

const p1 = computed(() => ((r1.value / R) ** 2).toFixed(2))
const p2 = computed(() => ((r2.value / R) ** 2).toFixed(2))
</script>

<div class="flex flex-col items-center mt-0 gap-8 select-none text-white">
  <div class="flex flex-col md:flex-row gap-16 items-start">
    <!-- 左側：状態遷移 + スライダー -->
    <div class="flex flex-col items-center justify-center gap-10">
      <!-- 状態遷移 -->
      <div class="flex items-center justify-center gap-3">
        <span>p₀exp(-iφ₀)|0⟩ + p₁ exp(-iφ₁)|1⟩</span>
        <span class="text-gray-400">⟶</span>
        <div class="flex flex-col border-l border-gray-600 pl-3">
          <span>|0⟩　
            <span class="text-gray-400">確率</span>
            <span class="text-blue-400">{{ p1 }}</span>
          </span>
          <span>|1⟩　
            <span class="text-gray-400">確率</span>
            <span class="text-green-400">{{ p2 }}</span>
          </span>
        </div>
      </div>
      <!-- スライダー（振幅 + 位相） -->
      <div class="flex flex-col gap-4 mt-0">
        <div class="flex gap-10">
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">|0⟩ 振幅 p₁={{ p1 }}</span>
            <input
              type="range"
              :min="0"
              :max="R"
              step="1"
              v-model.number="r1"
              @input="updateR2FromR1"
              class="accent-blue-400"
            />
          </label>
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">|1⟩ 振幅 p₂={{ p2 }}</span>
            <input
              type="range"
              :min="0"
              :max="R"
              step="1"
              v-model.number="r2"
              @input="updateR1FromR2"
              class="accent-green-400"
            />
          </label>
        </div>
        <div class="flex gap-10">
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">φ₁ (rad): {{ phi1.toFixed(2) }}</span>
            <input
              type="range"
              :min="0"
              :max="6.283"
              step="0.01"
              v-model.number="phi1"
              class="accent-blue-400"
            />
          </label>
          <label class="flex flex-col">
            <span class="text-sm text-gray-400 mb-1">φ₂ (rad): {{ phi2.toFixed(2) }}</span>
            <input
              type="range"
              :min="0"
              :max="6.283"
              step="0.01"
              v-model.number="phi2"
              class="accent-green-400"
            />
          </label>
        </div>
      </div>
    </div>
    <!-- 右側：確率 + 位相可視化 -->
    <div class="flex flex-col items-center gap-6">
      <!-- ヒストグラム -->
      <div class="relative w-[200px] h-[150px] bg-transparent">
        <div class="absolute left-0 bottom-0 w-full h-[2px] bg-gray-500"></div>
        <div class="absolute left-0 top-0 h-full w-[2px] bg-gray-500"></div>
        <div class="absolute top-0 left-3 text-sm text-gray-400">頻度</div>
        <div
          class="absolute bottom-0 bg-blue-400/60 transition-all duration-300"
          :style="{ left: '30px', width: '50px', height: `${(r1 / R) ** 2 * 120}px` }"
        ></div>
        <div
          class="absolute bottom-0 bg-green-400/60 transition-all duration-300"
          :style="{ left: '120px', width: '50px', height: `${(r2 / R) ** 2 * 120}px` }"
        ></div>
        <div class="absolute bottom-[-20px] left-[52px] text-sm text-gray-300">0</div>
        <div class="absolute bottom-[-20px] left-[142px] text-sm text-gray-300">1</div>
      </div>
      <!-- 位相付きの円 -->
      <div class="flex gap-20 items-center">
        <!-- |0⟩ -->
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative rounded-full border-2 border-white/60 bg-transparent"
          >
            <!-- 振幅 -->
            <div
              class="absolute rounded-full bg-blue-500/40 transition-all duration-100"
              :style="{
                width: `${r1 * 2}px`,
                height: `${r1 * 2}px`,
                left: '50%',
                top: '50%',
                transform: 'translate(-50%, -50%)'
              }"
            ></div>
            <!-- 位相線 -->
            <div
              class="absolute h-[2px] bg-blue-400 origin-left transition-transform duration-300"
              :style="{
                width: `${R}px`,
                left: '50%',
                top: '50%',
                transform: `rotate(${phi1 * 180 / Math.PI}deg)`
              }"
            ></div>
          </div>
          <p class="text-sm text-gray-300 mt-1">|0⟩</p>
        </div>
        <!-- |1⟩ -->
        <div class="flex flex-col items-center">
          <div
            :style="{ width: `${R * 2}px`, height: `${R * 2}px` }"
            class="relative rounded-full border-2 border-white/60 bg-transparent"
          >
            <!-- 振幅 -->
            <div
              class="absolute rounded-full bg-green-500/40 transition-all duration-100"
              :style="{
                width: `${r2 * 2}px`,
                height: `${r2 * 2}px`,
                left: '50%',
                top: '50%',
                transform: 'translate(-50%, -50%)'
              }"
            ></div>
            <!-- 位相線 -->
            <div
              class="absolute h-[2px] bg-green-400 origin-left transition-transform duration-300"
              :style="{
                width: `${R}px`,
                left: '50%',
                top: '50%',
                transform: `rotate(${phi2 * 180 / Math.PI}deg)`
              }"
            ></div>
          </div>
          <p class="text-sm text-gray-300 mt-1">|1⟩</p>
        </div>
      </div>
    </div>
  </div>
</div>

<style>
input[type='range'] {
  cursor: pointer;
}
</style>

---
transition: slide-left
---
# 第一部のまとめ
- 古典ビットに確率を導入することができる．
- 量子ビットは古典ビットに対して位相を導入したもの
- - 古典と同様にしてベクトルと行列を使った線形代数
- 我々がアクセスできる情報は振幅のみ
- - 位相を使って振幅を操作することで計算を行う．(Day2のアルゴリズムがこれに対応する)

なお量子コンピューターとは，ここまで説明した計算と測定を実際の物理系として実現したものなのです．
<div class="flex flex-col md:flex-row justify-center gap-6 mt-8">

  <!-- Card 1 -->
  <div class="relative w-64 h-50 overflow-hidden rounded-lg shadow-lg cursor-pointer group">
    <img src="/images/quantum-computers-and-accelerated-discovery_40645906341_o-1000.jpg" 
         class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
    <div class="absolute inset-0 bg-black bg-opacity-40 backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center text-center p-4">
      <div class="text-white">
        <h2 class="text-lg font-bold mb-1">超伝導方式</h2>
        <p class="text-sm text-white text-left whitespace-pre-line">
          IBMが主に開発．超伝導状態の量子性を活用した方式．
        </p>
        <a href="https://newsroom.ibm.com/media-quantum-innovation?keywords=quantum&l=50" 
     target="_blank" 
     class="text-sm text-blue-500 hover:underline">
      出典：IBM Quantum Newsroom
      </a>
      </div>
    </div>
  </div>

  <!-- Card 2 -->
  <div class="relative w-64 h-50 overflow-hidden rounded-lg shadow-lg cursor-pointer group">
    <img src=""
         class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
    <div class="absolute inset-0 bg-black bg-opacity-40 backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center text-center p-4">
      <div class="text-white">
        <h2 class="text-lg font-bold mb-1">イオントラップ方式</h2>
        <p class="text-sm">Research Assistant</p>
      </div>
    </div>
  </div>

  <!-- Card 3 -->
  <div class="relative w-64 h-50 overflow-hidden rounded-lg shadow-lg cursor-pointer group">
    <img src="/images/IMG_3301.jpg" 
         alt="Bob" 
         class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110">
    <div class="absolute inset-0 bg-black bg-opacity-40 backdrop-blur-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 flex items-center justify-center text-center p-4">
      <div class="text-white">
        <h2 class="text-lg font-bold mb-1">松尾泰せい</h2>
        <p class="text-sm">Lab Coordinator</p>
      </div>
    </div>
  </div>
</div>
---
transition: fade-out
---
# 第二部 レクチャー+ハンズオン
18:30~19:30

<div class="flex justify-center mt-12">
<div class="flex w-full max-w-3xl bg-#222222 rounded-lg overflow-hidden shadow-lg transition-all duration-300 hover:bg-#333333 cursor-pointer">
  
  <!-- 左：説明エリア -->
  <div class="flex flex-col justify-between p-6 flex-1">
    <div>
      <h3 class="text-xl font-bold text-white mb-2">量子ビットの操作</h3>
      <p class="text-sm text-gray-300">
        では量子ビットには基本的な操作が複数あります．ハンズオンを行って手を動かしながら実際に量子ビットを操作していきましょう！
      </p>
      <p class="text-sm text-gray-400 mb-3">講師：長谷川駿</p>
    </div>
    <!-- 左下のボタン -->
    <button @click="$slidev.nav.next" class="mt-4 w-40 py-2 px-4 border-1 border-white-500 text-white-500
               bg-transparent hover:bg-white hover:text-black transition-colors duration-200">
               始める
    </button>
  </div>
  
  <!-- 右：写真 -->
  <div class="w-55 h-full">
    <img src="/images/IMG_1947.png" alt="Quantum" class="w-full h-full object-cover">
  </div>
</div>
</div>

---
transition: fade-out
---
# 量子ビットの計算
ベクトルからベクトルに移す．これはユニタリ行列と呼ばれる行列に対応する．

説明したように，ベクトルからベクトルに移す操作は行列に対応している．

しかし，行列で写した後のベクトルは，実部の二乗の和が1である必要である．<br>
= そのような行列はユニタリ行列と呼ばれ，以下の性質を満たす：
$$
U: ユニタリ行列,\quad U^\dagger U = I(単位行列)
$$
ここで，$U^\dagger$はエルミート共役（転置＋複素共役）を表す．
$$
U =
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix},\quad
U =
\begin{bmatrix}
1 & 0 & 0 \\
0 & e^{i\theta} & 0 \\
0 & 0 & e^{i\phi}
\end{bmatrix}
$$
などの具体例がある．

- これらのユニタリゲートを総称して，量子ゲートと呼ぶ．

---
transition: slide-up
level: 2
---
# 1量子ビットの計算(Xゲート)
ここでは，それぞれx,y,z,hゲートの操作を説明する．

1量子ビット系は2x2行列である．その中でもよく使うユニタリ行列を説明する．

## Xゲート
行列は以下の通り：
$$ X:= 
\begin{bmatrix}
0 & 1 \\
1 & 0
\end{bmatrix}
$$

量子ビットに作用させると
$$
X (r_0\exp(-i\theta_0)\ket{0}+ r_1\exp(-i\theta_1)\ket{1} ) = r_1\exp(-i\theta_1)\ket{0}+ r_0\exp(-i\theta_0)\ket{1}
$$
となる．
- 別名 NOTゲート
- 量子ビットの状態 $\ket{0}$と$\ket{1}$を入れ替える
---
transition: fade-out
---
# Xゲートの可視化
Xゲートを直観的に理解する．

Xゲートは左右のCircleの入れ替えに対応する．
<script setup>
import { ref, watch } from 'vue'

const R = 60  // 大きな円の半径

// === 左側のボックス（量子ビット） ===
const rLeft0 = ref(R)
const rLeft1 = ref(0)
const angleL0 = ref(0)
const angleL1 = ref(0)

// 左の円の面積が一定になるよう更新
function updateRLeft0() {
  rLeft1.value = Math.sqrt(Math.max(R ** 2 - rLeft0.value ** 2, 0))
}
function updateRLeft1() {
  rLeft0.value = Math.sqrt(Math.max(R ** 2 - rLeft1.value ** 2, 0))
}

// === 右側のボックス（Xゲート後） ===
// 左側と連動、円を入れ替え
const rRight0 = ref(rLeft1.value) // 左側1 → 右側0
const rRight1 = ref(rLeft0.value) // 左側0 → 右側1
const angleR0 = ref(angleL1.value)
const angleR1 = ref(angleL0.value)

// 左側を監視して右側に反映
watch([rLeft0, rLeft1, angleL0, angleL1], () => {
  rRight0.value = rLeft1.value
  rRight1.value = rLeft0.value
  angleR0.value = angleL1.value
  angleR1.value = angleL0.value
})
</script>

<div class="flex gap-16 justify-center mt-10 text-white">
  <!-- 左：量子ビット -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">ゲート作用前</p>
    <div class="flex gap-16">
      <!-- |0⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft0 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleL0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rLeft0*2}px`,height:`${rLeft0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <!-- |1⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft1 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleL1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rLeft1*2}px`,height:`${rLeft1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
    <div class="flex gap-8 mt-6">
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rLeft0" @input="updateRLeft0" class="accent-blue-400 w-28"/>
        <input type="range" :min="0" :max="360" v-model.number="angleL0" class="accent-white w-28"/>
      </div>
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rLeft1" @input="updateRLeft1" class="accent-green-400 w-28"/>
        <input type="range" :min="0" :max="360" v-model.number="angleL1" class="accent-white w-28"/>
      </div>
    </div>
  </div>

  <!-- 右：Xゲート後 -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">Xゲート作用後</p>
    <div class="flex gap-16">
      <!-- X|ψ⟩の |0⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight0 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleR0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rRight0*2}px`,height:`${rRight0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <!-- X|ψ⟩の |1⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight1 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleR1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rRight1*2}px`,height:`${rRight1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
  </div>
</div>

---
transition: slide-up
level: 2
---
# 1量子ビットの計算(Yゲート)
ここでは，それぞれx,y,z,hゲートの操作を説明する．
## Yゲート
行列は以下の通り：
$$ Y := 
\begin{bmatrix}
0 & -i \\
i & 0
\end{bmatrix}
$$

量子ビットに作用させると
$$
Y \left( r_0 e^{-i\theta_0}\ket{0} + r_1 e^{-i\theta_1}\ket{1} \right)
= i r_1 e^{-i\theta_1}\ket{0} - i r_0 e^{-i\theta_0}\ket{1}
$$
となる．
- 位相を伴う状態反転ゲート
- $\ket{0}$と$\ket{1}$を入れ替えるが、係数に$\pm i$が付く

---
transition: fade-out
---
# Yゲートの可視化
Yゲートを直観的に理解する．

Yゲートは左右のCircleを入れ替えつつ，位相に ±90°の回転を加える．
<script setup>
import { ref, watch } from 'vue'

const R = 60  // 大きな円の半径

// === 左側のボックス（量子ビット） ===
const rLeft0 = ref(R)
const rLeft1 = ref(0)
const angleL0 = ref(0)
const angleL1 = ref(0)

// 左の円の面積が一定になるよう更新
function updateRLeft0() {
  rLeft1.value = Math.sqrt(Math.max(R ** 2 - rLeft0.value ** 2, 0))
}
function updateRLeft1() {
  rLeft0.value = Math.sqrt(Math.max(R ** 2 - rLeft1.value ** 2, 0))
}

// === 右側のボックス（Yゲート後） ===
// 左側と連動、円を入れ替え、位相に±90°加える
const rRight0 = ref(rLeft1.value) // 左側1 → 右側0
const rRight1 = ref(rLeft0.value) // 左側0 → 右側1
const angleR0 = ref(angleL1.value + 90) // +90°回転
const angleR1 = ref(angleL0.value - 90) // -90°回転

// 左側を監視して右側に反映
watch([rLeft0, rLeft1, angleL0, angleL1], () => {
  rRight0.value = rLeft1.value
  rRight1.value = rLeft0.value
  angleR0.value = angleL1.value + 90
  angleR1.value = angleL0.value - 90
})
</script>

<div class="flex gap-16 justify-center mt-10 text-white">
  <!-- 左：量子ビット -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">ゲート作用前</p>
    <div class="flex gap-16">
      <!-- |0⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft0 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleL0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rLeft0*2}px`,height:`${rLeft0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <!-- |1⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft1 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleL1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rLeft1*2}px`,height:`${rLeft1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
    <div class="flex gap-8 mt-6">
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rLeft0" @input="updateRLeft0" class="accent-blue-400 w-28"/>
        <input type="range" :min="0" :max="360" v-model.number="angleL0" class="accent-white w-28"/>
      </div>
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rLeft1" @input="updateRLeft1" class="accent-green-400 w-28"/>
        <input type="range" :min="0" :max="360" v-model.number="angleL1" class="accent-white w-28"/>
      </div>
    </div>
  </div>

  <!-- 右：Yゲート後 -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">Yゲート作用後</p>
    <div class="flex gap-16">
      <!-- Y|ψ⟩の |0⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight0 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleR0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rRight0*2}px`,height:`${rRight0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <!-- Y|ψ⟩の |1⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight1 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${-angleR1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rRight1*2}px`,height:`${rRight1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
  </div>
</div>
---
transition: slide-up
level: 2
---
# 1量子ビットの場合 (Zゲート)
ここでは、Zゲートの操作を説明する。

## Zゲート
行列は以下の通り：
$$ Z := 
\begin{bmatrix}
1 & 0 \\
0 & -1
\end{bmatrix}
$$

量子ビットに作用させると
$$
Z \left( r_0 e^{-i\theta_0}\ket{0} + r_1 e^{-i\theta_1}\ket{1} \right)
= r_0 e^{-i\theta_0}\ket{0} - r_1 e^{-i\theta_1}\ket{1}
$$
となる．

- $\ket{0}$ の振幅は変わらない
- $\ket{1}$ の振幅に −1 の位相を付与
- 振幅の大きさはそのまま、位相だけ変化する
---
transition: fade-out
---
# Zゲートの可視化
Zゲートを直観的に理解する．

Zゲートは位相だけを変えるゲート。$\ket{1}$ の位相に 180° を付与する。

<script setup>
import { ref, watch } from 'vue'

const R = 60  // 大きな円の半径

// === 左側のボックス（量子ビット） ===
const rLeft0 = ref(R)
const rLeft1 = ref(0)
const angleL0 = ref(0)
const angleL1 = ref(0)

// 左の円の面積が一定になるよう更新
function updateRLeft0() {
  rLeft1.value = Math.sqrt(Math.max(R ** 2 - rLeft0.value ** 2, 0))
}
function updateRLeft1() {
  rLeft0.value = Math.sqrt(Math.max(R ** 2 - rLeft1.value ** 2, 0))
}

// === 右側のボックス（Zゲート後） ===
// 左側と連動、面積はそのまま、|1⟩ の位相を180°回転
const rRight0 = ref(rLeft0.value)
const rRight1 = ref(rLeft1.value)
const angleR0 = ref(angleL0.value)
const angleR1 = ref(angleL1.value + 180)

// 左側を監視して右側に反映
watch([rLeft0, rLeft1, angleL0, angleL1], () => {
  rRight0.value = rLeft0.value
  rRight1.value = rLeft1.value
  angleR0.value = angleL0.value
  angleR1.value = angleL1.value + 180
})
</script>

<div class="flex gap-16 justify-center mt-10 text-white">
  <!-- 左：量子ビット -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">ゲート作用前</p>
    <div class="flex gap-16">
      <!-- |0⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft0 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleL0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rLeft0*2}px`,height:`${rLeft0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <!-- |1⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft1 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleL1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rLeft1*2}px`,height:`${rLeft1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
    <div class="flex gap-8 mt-6">
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rLeft0" @input="updateRLeft0" class="accent-blue-400 w-28"/>
        <input type="range" :min="0" :max="360" v-model.number="angleL0" class="accent-white w-28"/>
      </div>
      <div class="flex flex-col items-center">
        <input type="range" :min="0" :max="R" v-model.number="rLeft1" @input="updateRLeft1" class="accent-green-400 w-28"/>
        <input type="range" :min="0" :max="360" v-model.number="angleL1" class="accent-white w-28"/>
      </div>
    </div>
  </div>

  <!-- 右：Zゲート後 -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">Zゲート作用後</p>
    <div class="flex gap-16">
      <!-- |0⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight0 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleR0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rRight0*2}px`,height:`${rRight0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <!-- |1⟩ -->
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight1 > 0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleR1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rRight1*2}px`,height:`${rRight1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
  </div>
</div>

---
transition: slide-up
level: 2
---
# 1量子ビットの計算 (Hゲート)
## Hゲート
行列は以下の通り：
$$ H := \frac{1}{\sqrt{2}}
\begin{bmatrix}
1 & 1 \\
1 & -1
\end{bmatrix}
$$

量子ビットに作用させると
$$
H \left( r_0 e^{-i\theta_0}\ket{0} + r_1 e^{-i\theta_1}\ket{1} \right)
= \frac{r_0 e^{-i\theta_0} + r_1 e^{-i\theta_1}}{\sqrt{2}} \ket{0} 
+ \frac{r_0 e^{-i\theta_0} - r_1 e^{-i\theta_1}}{\sqrt{2}} \ket{1}
$$

- $|0\rangle$と$|1\rangle$ の重ね合わせを作る
- 量子計算に置いてかなり重要

---
transition: fade-out
---
# Hゲートの可視化
Hゲートは 状態の重ね合わせを作るゲート。
- $|0\rangle$と $|1\rangle$ の両方の振幅を等しい大きさに混ぜる。

<script setup>
import { ref, watch } from 'vue'

const R = 60  // 大きな円の半径

// === 左側ボックス（元の量子ビット） ===
const rLeft0 = ref(R)
const rLeft1 = ref(0)
const angleL0 = ref(0)
const angleL1 = ref(0)

// 面積が一定になるように更新
function updateRLeft0() {
  rLeft1.value = Math.sqrt(Math.max(R ** 2 - rLeft0.value ** 2, 0))
}
function updateRLeft1() {
  rLeft0.value = Math.sqrt(Math.max(R ** 2 - rLeft1.value ** 2, 0))
}

// === 右側ボックス（Hゲート後） ===
const rRight0 = ref(R / Math.sqrt(2))  // 左右同じ大きさ
const rRight1 = ref(R / Math.sqrt(2))
const angleR0 = ref(0)
const angleR1 = ref(0)

// 左側を監視して右側をHゲート作用後に反映
watch([rLeft0, rLeft1, angleL0, angleL1], () => {
  // 左側の複素数表現
  const c0 = math.complex({ 
    r: rLeft0.value, 
    phi: angleL0.value * Math.PI / 180 
  })
  const c1 = math.complex({ 
    r: rLeft1.value, 
    phi: angleL1.value * Math.PI / 180 
  })

  // Hゲート作用
  const h0 = math.divide(math.add(c0, c1), Math.sqrt(2))
  const h1 = math.divide(math.subtract(c0, c1), Math.sqrt(2))

  // 半径と角度に変換
  rRight0.value = Math.hypot(h0.re, h0.im)
  angleR0.value = Math.atan2(h0.im, h0.re) * 180 / Math.PI

  rRight1.value = Math.hypot(h1.re, h1.im)
  angleR1.value = Math.atan2(h1.im, h1.re) * 180 / Math.PI
})
</script>

<div class="flex gap-16 justify-center mt-10 text-white">
  <!-- 左：元の量子ビット -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">元の量子ビット |ψ⟩</p>
    <div class="flex gap-16">
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft0>0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleL0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rLeft0*2}px`,height:`${rLeft0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rLeft1>0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleL1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rLeft1*2}px`,height:`${rLeft1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
  </div>

  <!-- 右：Hゲート後 -->
  <div class="p-6 border rounded-2xl bg-black/40">
    <p class="font-semibold mb-4">H|ψ⟩</p>
    <div class="flex gap-16">
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight0>0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleR0}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-blue-500/40 transition-all"
               :style="{width:`${rRight0*2}px`,height:`${rRight0*2}px`}"></div>
        </div>
        <p>|0⟩</p>
      </div>
      <div class="relative flex flex-col items-center">
        <div class="relative rounded-full border-2 border-white/60 flex justify-center items-center"
             :style="{width: `${R*2}px`, height: `${R*2}px`}">
          <div v-if="rRight1>0" class="absolute bg-white"
               :style="{width:'2px',height:`${R}px`,
                        transform:`rotate(${angleR1}deg) translateY(-${R/2}px)`}"></div>
          <div class="rounded-full bg-green-500/40 transition-all"
               :style="{width:`${rRight1*2}px`,height:`${rRight1*2}px`}"></div>
        </div>
        <p>|1⟩</p>
      </div>
    </div>
  </div>
</div>

---
transition: fade-out
---
# 量子回路(1量子ビットの計算)
量子ゲートの操作を可視化する方法
<div style="position:relative;padding-bottom:56.25%;">
    <!-- 56.25 comes from aspect ratio of 16:9, change this accordingly -->
    <iframe
        style="width:80%;height:80%;position:absolute;left:0px;top:0px;"
        frameborder="0"
        width="100%"
        height="100%"
        allowfullscreen
        allow="autoplay"
        src="OneQubit.html">
    </iframe>
</div>

https://qniapp.net/%7B%22cols%22%3A%5B%5B%22%7C0%3E%22%5D%5D%7D
---
transition: fade-out
---
# プログラミングを使った演習１
量子コンピューティングはどんなことかを説明する

量子プログラミング$\approx$量子回路を作成すること=行列を作用させること

なぜ$\approx$なのか？
- 作成した回路がより効率的に作用するための最適化
- 実際の量子コンピューティングに作成した回路を埋め込むための必要な操作
- などなど..

の追加の操作が必要．これらが実際にコード上でどのように動いているかを見ていきます．

ここでは
- Pythonでのパッケージのインストール
- 1量子ビットに対するゲート操作

を説明していくよ．

Google Colab のURLを貼る

---
transition: fade-out
layout: two-cols
layoutClass: gap-20
---
# 2量子ビットの計算1(数学)
時間がないので飛ばします．気になる人は見てみてください

2量子ビット系では，以下の4つのベクトルを定めます：
$$\small
\ket{00}=
\begin{bmatrix}
1\\0\\0\\0
\end{bmatrix},\ 
\ket{01}=
\begin{bmatrix}
0\\1\\0\\0
\end{bmatrix},\ 
\ket{10}=
\begin{bmatrix}
0\\0\\1\\0
\end{bmatrix},\
\ket{11}=
\begin{bmatrix}
0\\0\\0\\1
\end{bmatrix}
$$

この時，
$$\small
\ket{\underbrace{0}_{1番目の量子ビット}\quad \underbrace{0}_{0番目の量子ビット}}
$$

のようにすると，0番目，または1番目の量子ビットのみに特定のゲートを作用させることができます．具体的には

::right::

0番目の量子ビットのみに作用させたいゲートを右上に埋め込み，右下は単位行列にします：
(Xゲートを0番目の作用させたい時)
$$\small
\begin{bmatrix}
X & 0 \\
0 & I
\end{bmatrix}=
\begin{bmatrix}
0 & 1 & 0 & 0\\
1 & 0 & 0 & 0\\
0 & 0 & 1 & 0\\
0 & 0 & 0 & 1
\end{bmatrix}
$$

> もちろんユニタリ行列です．

逆に，1番目の量子ビットのみに作用させたいゲートを右下に埋め込み，右上は単位行列にします：
$$\small
\begin{bmatrix}
I & 0 \\
0 & X
\end{bmatrix}=
\begin{bmatrix}
1 & 0 & 0 & 0\\
0 & 1 & 0 & 0\\
0 & 0 & 0 & 1\\
0 & 0 & 1 & 0
\end{bmatrix}
$$

> もちろんユニタリ行列です．

---
transition: fade-out
---
# 2量子ビットの計算1(可視化)
個別の量子ビットに対する操作をCircle Notationで理解する

<div style="position:relative;padding-bottom:56.25%;">
    <!-- 56.25 comes from aspect ratio of 16:9, change this accordingly -->
    <iframe
        style="width:80%;height:80%;position:absolute;left:0px;top:0px;"
        frameborder="0"
        width="100%"
        height="100%"
        allowfullscreen
        allow="autoplay"
        src="TwoQubit.html">
    </iframe>
</div>

---
transition: fade-out
---
# 2量子ビットの計算2
CXゲートの操作を説明する

それぞれの個別の操作じゃなくても，2つの量子ビットにまたがる操作が存在します．
この中でも一番重要なゲートがCXゲートです．
## CX(CNOTとも呼ばれる)
制御量子ビットが |1⟩ のとき、ターゲット量子ビットに X ゲートを作用させる：

$$\small
\mathrm{CX}(0,1) =
\begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 \\
0 & 0 & 1 & 0
\end{bmatrix},\quad
\mathrm{CX}\ket{00} = \ket{00},\mathrm{CX}\ket{01} = \ket{01},\mathrm{CX}\ket{10} = \ket{11},\mathrm{CX}\ket{11} = \ket{10}
$$

- 制御が 0 → 何もしない
- 制御が 1 → ターゲットの位相を反転（ビット反転）

>もちろん，ユニタリ行列です．
---
transition: fade-out
---
# 2量子ビットの計算2 (CNOTゲートの可視化1)
2量子ビット系は，4x4のユニタリ行列
<div style="position:relative;padding-bottom:56.25%;">
    <!-- 56.25 comes from aspect ratio of 16:9, change this accordingly -->
    <iframe
        style="width:80%;height:80%;position:absolute;left:0px;top:0px;"
        frameborder="0"
        width="100%"
        height="100%"
        allowfullscreen
        allow="autoplay"
        src="TwoQubit_cx1.html">
    </iframe>
</div>
---
transition: fade-out
---
# 2量子ビットの計算2 (CNOTゲートの可視化2)
2量子ビット系は，4x4のユニタリ行列
<div style="position:relative;padding-bottom:56.25%;">
    <!-- 56.25 comes from aspect ratio of 16:9, change this accordingly -->
    <iframe
        style="width:80%;height:80%;position:absolute;left:0px;top:0px;"
        frameborder="0"
        width="100%"
        height="100%"
        allowfullscreen
        allow="autoplay"
        src="TwoQubit_cx2.html">
    </iframe>
</div>

---
transition: fade-out
---

# プログラミングを使った演習2
作ってくれた資料で演習を行う

これらをもとに，2量子ビットの操作に関して学んでいくよ．

時間が余ったら時間が余った人のための演習問題とか解いてみてね

---
transition: fade-out
---
# 第二部のまとめ
簡単にまとめを行う+残りの部分で実際に実機に繋ぐ方法があることも解説してみる．

---
transition: fade-out
---
# 宣伝1
なんと，量子情報で著名なMITの教授が科学大で量子コンピューティングの公演を行います！
<iframe
  src="https://docs.google.com/gview?url=https://www.phys.sci.isct.ac.jp/wp/wp-content/uploads/2025/10/Seminar_-Seth-Lloyd.pdf&embedded=true"
  style="width: 100%; height: 100%; border: none; border-radius: 8px;"
></iframe>

---
transition: fade-out
---
# 宣伝2
今回，協賛のQuantum Universeの宣伝です！Quantum Universeを運営している大関研のMVです！

<div class="flex justify-center mt-8">
  <iframe
    width="770"
    height="400"
    src="https://www.youtube.com/embed/wJNDUPItFVs?si=IHg5HE_jO2oGaX6l"
    title="YouTube video player"
    frameborder="0"
    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
    allowfullscreen
    class="rounded-2xl shadow-lg"
  ></iframe>
</div>

---
transition: fade-out
---
# 宣伝3
量子とプログラミングを使って，何かやりませんか？(松本さんが宣伝してもいいんじゃない？)


---
theme: default
title: QQF25 Science Tokyo Day1
class: text-center font-sans
transition: slide-left
mdc: true
duration: 35min
layout: intro

# 背景をグラデーション風に
background: linear-gradient(180deg, #0f1c47 0%, #1e2a78 100%)
---

<div class="flex flex-col items-center justify-center h-full gap-0">

  <div>
    <h1 class="leading-[5]">Qiskit Fall Fest 2025</h1>
    <h2 class="text-2xl text-white mt-2">Science Tokyo</h2>
  </div>

  <div 
    class="mt-6 mx-auto py-3 px-8 w-fit rounded-lg shadow-lg text-white font-bold cursor-pointer
           relative overflow-hidden text-center transition-all duration-500
           hover:scale-[1.03] active:scale-[0.98]"
  >
    <!-- 背景アニメーション -->
    <div class="absolute inset-0 bg-gradient-to-r from-purple-700 via-blue-500 to-cyan-400
                animate-gradient-move opacity-90 rounded-lg -z-10"></div>
    <!-- テキスト -->
    <span class="inline-flex items-center justify-center tracking-[0.3em] whitespace-nowrap">
      量子コンピューティングを学ぶ第一歩
    </span>
  </div>
</div>

<style>
h1 {
  font-size: 3rem;
  background: linear-gradient(90deg, #8b5cf6, #3b82f6, #06b6d4);
  background-size: 200% 200%;
  animation: gradient-move 6s ease-in-out infinite;
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent
}

@keyframes gradient-move {
  0%   { background-position: 0% 50%; }
  50%  { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}

.animate-gradient-move {
  background-size: 200% 200%;
  animation: gradient-move 6s ease-in-out infinite;
}
</style>