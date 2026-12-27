F = "const f$=n=>Math.round(n).toLocaleString();"
SALES = [
 dict(slug="arari", title="粗利・粗利率計算(売価・原価)", desc="売価と原価から粗利・粗利率・原価率を計算。目標粗利率からの必要売価も逆算。",
  body='<label>売価(円)<input id="p" type="number" value="10000"></label><label>原価(円)<input id="c" type="number" value="7000"></label><label>目標粗利率(%)<input id="g" type="number" value="35"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const p=+$("p").value,c=+$("c").value,g=+$("g").value/100;const a=p-c;
$("r").innerHTML=`粗利: <b>${f$(a)}円</b><br>粗利率: <b>${p?(a/p*100).toFixed(1):0}%</b>(原価率 ${p?(c/p*100).toFixed(1):0}%)<br>マークアップ率: <b>${c?(a/c*100).toFixed(1):0}%</b><br>粗利率${(g*100).toFixed(0)}%にする必要売価: <b>${g<1?f$(c/(1-g)):"-"}円</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="見積や値引きの判断に必要な粗利を計算します。粗利率は売価に対する粗利の割合、マークアップ率は原価に対する粗利の割合で、混同しやすいので両方を表示しています。"),
 dict(slug="mokuhyo", title="売上目標の達成率・必要日額計算", desc="月間目標・現在の売上・残り営業日から、達成率と1日あたりに必要な売上を計算。",
  body='<label>月間目標(円)<input id="t" type="number" value="3000000"></label><label>現在の売上(円)<input id="n" type="number" value="1200000"></label><label>残り営業日数<input id="d" type="number" value="12"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const t=+$("t").value,n=+$("n").value,d=+$("d").value;const rem=Math.max(t-n,0);
$("r").innerHTML=`達成率: <b>${t?(n/t*100).toFixed(1):0}%</b><br>目標まで残り: <b>${f$(rem)}円</b><br>1日あたり必要額: <b>${d>0?f$(rem/d):"-"}円</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="月末に向けて、あといくら売ればよいかを逆算します。週次の進捗確認や、営業会議での報告に使えます。"),
 dict(slug="mitsumori", title="見積金額計算(数量・値引き・消費税)", desc="単価×数量から値引き後の小計・消費税・税込合計を計算。",
  body='<label>単価(円)<input id="u" type="number" value="50000"></label><label>数量<input id="q" type="number" value="10"></label><label>値引き率(%)<input id="d" type="number" value="5"></label><label>税率<select id="x"><option value="10">10%</option><option value="8">8%</option></select></label><div class="res" id="r"></div>',
  js=F+'''function f(){const u=+$("u").value,q=+$("q").value,d=+$("d").value/100,x=+$("x").value/100;
const s=u*q,s2=Math.floor(s*(1-d)),tax=Math.floor(s2*x);
$("r").innerHTML=`定価合計: ${f$(s)}円<br>値引き額: ${f$(s-s2)}円<br>値引き後(税抜): <b>${f$(s2)}円</b><br>消費税: ${f$(tax)}円<br>税込合計: <b>${f$(s2+tax)}円</b>`}
document.querySelectorAll("input,select").forEach(e=>e.oninput=f);f();''',
  text="見積書の金額確認用です。端数は切り捨てで計算しています。正式な見積書の端数処理は社内ルールに従ってください。"),
 dict(slug="sales-mail", title="営業メール文面ジェネレーター", desc="初回アポ依頼・訪問お礼・日程調整・見積送付・フォローの営業メールを自動作成。",
  body='<label>種類<select id="k"><option value="0">初回アポイント依頼</option><option value="1">訪問のお礼</option><option value="2">日程調整</option><option value="3">見積書の送付</option><option value="4">ご検討状況の確認</option></select></label><label>相手の会社名<input id="a" value="株式会社〇〇"></label><label>相手のお名前<input id="b" value="山田"></label><label>自社名<input id="c" value="株式会社△△"></label><label>自分の名前<input id="d" value="鈴木"></label><label>商材・用件<input id="e" value="業務効率化サービス"></label><textarea id="o" rows="14"></textarea><button id="cp">コピー</button>',
  js='''function f(){const a=$("a").value,b=$("b").value,c=$("c").value,d=$("d").value,e=$("e").value;
const H=`${a}\\n${b}様\\n\\nお世話になっております。\\n${c}の${d}です。\\n\\n`;const S=`\\n\\n何卒よろしくお願い申し上げます。\\n\\n${c}\\n${d}`;
const T=[`突然のご連絡失礼いたします。\\n${e}についてご案内したくご連絡いたしました。\\n\\n貴社の課題解決に貢献できると考え、30分ほどお時間をいただけないでしょうか。\\n候補日をお知らせいただければ、ご都合に合わせます。`,
`本日はお忙しい中、貴重なお時間をいただき誠にありがとうございました。\\n${e}についてお伝えした内容で、ご不明点がございましたらお気軽にご連絡ください。\\n\\n次のステップとして、改めてご提案資料をお送りいたします。`,
`${e}の件で、改めてお打ち合わせの日程を調整させてください。\\n以下の候補日はいかがでしょうか。\\n\\n・〇月〇日(〇) 〇時〜\\n・〇月〇日(〇) 〇時〜\\n・〇月〇日(〇) 〇時〜\\n\\n上記以外でもご都合のよい日時があればお知らせください。`,
`${e}のお見積書をお送りいたします。\\n添付ファイルをご確認いただけますと幸いです。\\n\\n内容について、ご不明点やご要望がございましたらお申し付けください。`,
`先日ご案内した${e}について、その後ご検討状況はいかがでしょうか。\\n\\nご質問や追加でご確認されたい点がございましたら、いつでもお申し付けください。\\nお打ち合わせのお時間をいただくことも可能です。`];
const sub=["ご挨拶とご提案のお願い","本日のお礼","日程調整のお願い","お見積書送付のご連絡","ご検討状況のご確認"];
$("o").value=`件名: 【${c}】${sub[$("k").value]}\\n\\n`+H+T[$("k").value]+S}
document.querySelectorAll("input,select").forEach(e=>e.oninput=f);$("cp").onclick=()=>navigator.clipboard.writeText($("o").value);f();''',
  text="営業メールの下書きを作成します。そのまま送らず、相手や状況に合わせて必ず手直ししてください。入力内容は外部に送信されません。"),
 dict(slug="eigyobi", title="営業日数計算(土日を除く)", desc="2つの日付の間の営業日数(土日除く)を計算。納期や締め切りの確認に。",
  body='<label>開始日<input id="a" type="date"></label><label>終了日<input id="b" type="date"></label><div class="res" id="r"></div>',
  js='''const d0=new Date().toISOString().slice(0,10);$("a").value=d0;$("b").value=d0;
function f(){let a=new Date($("a").value),b=new Date($("b").value);if(isNaN(a)||isNaN(b)){$("r").textContent="日付を入力";return}
let n=0,t=0;for(let d=new Date(a);d<=b;d.setDate(d.getDate()+1)){t++;const w=d.getDay();if(w!=0&&w!=6)n++}
$("r").innerHTML=`営業日数(土日除く・両端含む): <b>${n}</b>日<br>暦日数: ${t}日`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="土曜・日曜を除いた日数を数えます。祝日や会社の休業日は含まれていないため、実際の営業日数は少なくなる場合があります。"),
 dict(slug="pipeline", title="案件の加重売上(受注確度)計算", desc="案件ごとの金額×受注確度で、見込み売上を合計。パイプライン管理に。",
  body='<p>1行に「金額,確度%」の形式で入力(例: 1000000,50)</p><textarea id="t" rows="8">1000000,50\n500000,80\n2000000,20</textarea><div class="res" id="r"></div>',
  js=F+'''function f(){let s=0,w=0,n=0;$("t").value.split("\\n").forEach(l=>{const p=l.split(/[,\\s]+/).map(Number);if(p.length>=2&&!isNaN(p[0])&&!isNaN(p[1])){s+=p[0];w+=p[0]*p[1]/100;n++}});
$("r").innerHTML=`案件数: ${n}件<br>案件総額: <b>${f$(s)}円</b><br>加重見込み売上: <b>${f$(w)}円</b><br>平均確度: ${s?(w/s*100).toFixed(1):0}%`}
$("t").oninput=f;f();''',
  text="受注確度を掛け合わせた見込み売上を計算します。確度の基準(A=80%、B=50%など)は社内でそろえておくと、予測の精度が上がります。"),
 dict(slug="sonneki", title="損益分岐点計算", desc="固定費・販売単価・変動費から損益分岐点の販売数量と売上高を計算。",
  body='<label>固定費(円/月)<input id="f" type="number" value="500000"></label><label>販売単価(円)<input id="p" type="number" value="3000"></label><label>変動費(1個あたり・円)<input id="v" type="number" value="1200"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const fx=+$("f").value,p=+$("p").value,v=+$("v").value;const m=p-v;
$("r").innerHTML=m>0?`1個あたり利益(限界利益): <b>${f$(m)}円</b><br>損益分岐点の販売数: <b>${Math.ceil(fx/m).toLocaleString()}個</b><br>損益分岐点の売上高: <b>${f$(Math.ceil(fx/m)*p)}円</b>`:"販売単価が変動費を上回っていません"}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="利益がゼロになる販売数量を計算します。新商品の価格設定や、新規出店・新規施策の判断材料になります。"),
 dict(slug="shiharai", title="請求・支払期日計算(締め日・支払サイト)", desc="取引日・締め日・支払サイトから支払期日を計算。月末締め翌月末払いなどに対応。",
  body='<label>取引日(請求日)<input id="a" type="date"></label><label>締め日<select id="c"><option value="31">月末</option><option value="25">25日</option><option value="20">20日</option><option value="15">15日</option><option value="10">10日</option></select></label><label>支払月<select id="m"><option value="1">翌月</option><option value="2">翌々月</option></select></label><label>支払日<select id="p"><option value="31">末日</option><option value="25">25日</option><option value="20">20日</option><option value="15">15日</option><option value="10">10日</option></select></label><div class="res" id="r"></div>',
  js='''$("a").value=new Date().toISOString().slice(0,10);
const W=["日","月","火","水","木","金","土"];
function f(){const t=new Date($("a").value);if(isNaN(t)){$("r").textContent="日付を入力";return}
const c=+$("c").value,m=+$("m").value,p=+$("p").value;
const last=(y,mo)=>new Date(y,mo+1,0).getDate();
let y=t.getFullYear(),mo=t.getMonth();const cd=Math.min(c,last(y,mo));
if(t.getDate()>cd){mo++}
const close=new Date(y,mo,Math.min(c,last(y,mo)));
const py=new Date(y,mo+m,1);const pay=new Date(py.getFullYear(),py.getMonth(),Math.min(p,last(py.getFullYear(),py.getMonth())));
const fmt=d=>`${d.getFullYear()}年${d.getMonth()+1}月${d.getDate()}日(${W[d.getDay()]})`;
$("r").innerHTML=`締め日: <b>${fmt(close)}</b><br>支払期日: <b>${fmt(pay)}</b><br><small>※土日祝にあたる場合は、取引先との取り決めに従って前倒し・後ろ倒しになります。</small>`}
document.querySelectorAll("input,select").forEach(e=>e.oninput=f);f();''',
  text="請求書をいつ出すと、いつ入金されるかを確認できます。「月末締め翌月末払い」「20日締め翌月10日払い」などの条件に対応しています。"),
]
SALES_FAQ = {
"arari":[("粗利率と原価率の違いは？","粗利率は売価に対する粗利の割合、原価率は売価に対する原価の割合です。合計は100%になります。"),("マークアップ率とは？","原価にどれだけ上乗せしたかの割合です。粗利率とは分母が違うため、同じ数字になりません。")],
"mokuhyo":[("残り営業日数はどう数えますか？","土日祝を除いた、月末までの稼働日です。営業日の数え方は営業日数計算ツールも使えます。"),("必要額が大きすぎる場合は？","追加の案件創出や、受注見込みの高い案件の前倒しを検討する目安にしてください。")],
"mitsumori":[("値引きは税抜と税込のどちらに適用しますか？","このツールは税抜金額に値引きを適用し、そのあとで消費税を計算します。"),("端数処理はどうなりますか？","小計・消費税ともに切り捨てです。社内ルールに合わせて調整してください。")],
"sales-mail":[("そのまま送ってよいですか？","下書きとしてご利用ください。相手の状況や関係性に合わせて、必ず文面を確認・修正してください。"),("入力した情報は保存されますか？","保存も送信もされません。ブラウザ内で作成されます。")],
"eigyobi":[("祝日は除外されますか？","いいえ。土日のみを除外します。祝日や休業日は別途差し引いてください。"),("開始日と終了日は含まれますか？","はい。両端を含めて数えます。")],
"pipeline":[("確度はどう決めればよいですか？","受注フェーズごとに基準を決めるのが一般的です(例: 提案=20%、見積提出=50%、最終交渉=80%)。"),("加重売上と予算の関係は？","加重売上が目標を下回る場合は、新規案件の追加が必要というサインです。")],
"sonneki":[("損益分岐点とは？","売上と費用が等しく、利益がゼロになる点です。これを超えると黒字になります。"),("変動費と固定費の違いは？","変動費は販売数量に比例して増える費用(仕入れ・配送費など)、固定費は売上に関わらず発生する費用(家賃・人件費など)です。")],
"shiharai":[("「月末締め翌月末払い」はいつ支払われますか？","例: 4月15日の取引は4月末で締まり、5月末が支払期日です。"),("支払日が休日の場合は？","契約や取引先の規定によります。前営業日払い・翌営業日払いなど、事前に確認してください。")],
}

SALES += [
 dict(slug="funnel", title="必要な商談数・アポ数の逆算計算", desc="売上目標・平均単価・成約率から、必要な受注数・アポ数・架電数を逆算。",
  body='<label>月間売上目標(円)<input id="t" type="number" value="3000000"></label><label>平均受注単価(円)<input id="u" type="number" value="300000"></label><label>アポ→受注の成約率(%)<input id="c" type="number" value="25"></label><label>架電→アポの獲得率(%)<input id="a" type="number" value="3"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const t=+$("t").value,u=+$("u").value,c=+$("c").value/100,a=+$("a").value/100;
if(!(u>0&&c>0&&a>0)){$("r").textContent="単価・率は0より大きい値を入力";return}
const o=Math.ceil(t/u),ap=Math.ceil(o/c),ca=Math.ceil(ap/a);
$("r").innerHTML=`必要な受注数: <b>${o.toLocaleString()}件</b><br>必要なアポ数: <b>${ap.toLocaleString()}件</b><br>必要な架電数: <b>${ca.toLocaleString()}件</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="売上目標から、受注・アポ・架電に必要な数を逆算します。成約率や獲得率は、過去の実績の平均値を入れると、実際に近い目安になります。"),
 dict(slug="ltv", title="顧客生涯価値(LTV)計算", desc="平均単価・購入頻度・継続年数から顧客生涯価値(LTV)と、獲得コストとの比率を計算。",
  body='<label>平均購入単価(円)<input id="p" type="number" value="8000"></label><label>年間購入回数<input id="n" type="number" value="4"></label><label>継続年数<input id="y" type="number" value="3"></label><label>粗利率(%)<input id="g" type="number" value="40"></label><label>顧客獲得コスト(円)<input id="k" type="number" value="15000"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const p=+$("p").value,n=+$("n").value,y=+$("y").value,g=+$("g").value/100,k=+$("k").value;
const s=p*n*y,gp=s*g;
$("r").innerHTML=`売上ベースLTV: <b>${f$(s)}円</b><br>粗利ベースLTV: <b>${f$(gp)}円</b><br>LTV÷獲得コスト: <b>${k>0?(gp/k).toFixed(2):"-"}倍</b>(一般に3倍以上が目安と言われます)`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="1人の顧客が取引期間全体でもたらす価値を計算します。獲得コストの上限を決めたり、継続施策に投資する判断材料にします。3倍の目安は業種で異なる一般論です。"),
 dict(slug="nouki-gyakusan", title="納期からの逆算(営業日)", desc="納期日から、必要な営業日数ぶん前の開始期限を逆算。土日を除いて計算。",
  body='<label>納期日<input id="a" type="date"></label><label>必要な営業日数<input id="n" type="number" value="10"></label><div class="res" id="r"></div>',
  js='''$("a").value=new Date(Date.now()+30*864e5).toISOString().slice(0,10);
const W=["日","月","火","水","木","金","土"];
function f(){const d=new Date($("a").value),n=+$("n").value;if(isNaN(d)||!(n>=0)){$("r").textContent="入力を確認";return}
let c=0;while(c<n){d.setDate(d.getDate()-1);const w=d.getDay();if(w!=0&&w!=6)c++}
$("r").innerHTML=`開始期限: <b>${d.getFullYear()}年${d.getMonth()+1}月${d.getDate()}日(${W[d.getDay()]})</b><br><small>※土日のみ除外。祝日・休業日は含まれていません。</small>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="納期から逆算して、いつまでに作業を始める必要があるかを求めます。祝日や会社の休業日は考慮されないため、余裕を持って確認してください。"),
]
SALES_FAQ.update({
"funnel":[("成約率や獲得率はどう決めればよいですか？","過去3か月程度の実績の平均を使います。実績がない場合は、まず仮の数値で試算し、実績が出たら置き換えてください。"),("結果が大きすぎる場合は？","単価の引き上げ、成約率の改善、紹介などの別の流入経路を検討する材料にしてください。")],
"ltv":[("LTVとは何ですか？","1人の顧客が取引期間全体で生み出す売上や利益の合計です。顧客生涯価値とも呼ばれます。"),("獲得コストはどう数えますか？","広告費や営業の人件費など、新規顧客を獲得するためにかかった費用を、獲得した顧客数で割った値です。"),("3倍という目安は絶対ですか？","いいえ。一般によく言われる目安で、業種や事業の段階によって適切な水準は異なります。")],
"nouki-gyakusan":[("営業日はどう数えますか？","土曜・日曜を除いた日数です。納期日当日は数えず、その前の日から数えます。"),("祝日は考慮されますか？","いいえ。祝日や会社の休業日は含まれません。必要に応じて、余裕を持った日数を入力してください。")],
})

SALES += [
 dict(slug="neage", title="値上げ後の許容販売減少率の計算", desc="値上げしても粗利を維持するために、販売数がどこまで減ってよいかを計算。",
  body='<label>現在の販売単価(円)<input id="p" type="number" value="1000"></label><label>1個あたりの原価・変動費(円)<input id="c" type="number" value="600"></label><label>値上げ率(%)<input id="r" type="number" value="10"></label><div class="res" id="r2"></div>',
  js=F+'''function f(){const p=+$("p").value,c=+$("c").value,r=+$("r").value/100;const np=p*(1+r);const o=p-c,n=np-c;
$("r2").innerHTML=n>0&&o>0?`新しい単価: <b>${f$(np)}円</b><br>粗利を維持できる販売数の下限: 現在の<b>${(o/n*100).toFixed(1)}%</b><br>許容できる販売数の減少: <b>${((1-o/n)*100).toFixed(1)}%</b>まで`:"単価が原価を上回るように入力してください"}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="値上げ後に販売数が減っても、粗利の合計が変わらない水準を計算します。実際の需要の変化は商品や市場で異なるため、あくまで判断の目安としてお使いください。"),
 dict(slug="gensen", title="報酬の源泉徴収税額の計算(目安)", desc="報酬額から源泉徴収税額(10.21%・20.42%)と差引支払額を計算。請求書の確認に。",
  body='<label>報酬額(税抜・円)<input id="a" type="number" value="300000"></label><label>消費税率<select id="x"><option value="10">10%</option><option value="8">8%</option><option value="0">なし</option></select></label><div class="res" id="r"></div>',
  js=F+'''function f(){const a=+$("a").value,x=+$("x").value/100;
const g=a<=1000000?Math.floor(a*0.1021):Math.floor(1000000*0.1021+(a-1000000)*0.2042);const tax=Math.floor(a*x);
$("r").innerHTML=`源泉徴収税額: <b>${f$(g)}円</b><br>請求額(税込): ${f$(a+tax)}円<br>差引支払額: <b>${f$(a+tax-g)}円</b>`}
document.querySelectorAll("input,select").forEach(e=>e.oninput=f);f();''',
  text="報酬の源泉徴収の目安を計算します。税率は、1回の支払が100万円以下の部分が10.21%、超える部分が20.42%(復興特別所得税を含む)として計算しています。消費税が請求書で区分されている場合は、報酬本体のみが対象です。対象となる報酬の種類や正式な取り扱いは、国税庁の案内や税理士にご確認ください。"),
 dict(slug="hiwari", title="日割り計算", desc="月額料金と利用日数から日割り金額を計算。月の途中の契約・解約の見積に。",
  body='<label>月額料金(円)<input id="m" type="number" value="30000"></label><label>その月の日数<input id="d" type="number" value="30"></label><label>利用日数<input id="u" type="number" value="12"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const m=+$("m").value,d=+$("d").value,u=+$("u").value;
$("r").innerHTML=d>0?`日割り金額: <b>${f$(m*u/d)}円</b><br>1日あたり: ${f$(m/d)}円`:"月の日数を入力"}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="月の途中で契約・解約する場合の金額を、月額÷その月の日数×利用日数で計算します。端数は四捨五入です。契約によって計算方法(30日固定など)が異なる場合があります。"),
]
SALES_FAQ.update({
"neage":[("計算の考え方は？","値上げ後の1個あたり粗利で、現在の粗利の合計を割ります。それで求めた販売数が、粗利を維持できる最低ラインです。"),("需要が減る度合いも分かりますか？","いいえ。実際にどれだけ売れ行きが変わるかは、商品や競合の状況で異なります。")],
"gensen":[("源泉徴収の対象になる報酬とは？","原稿料、講演料、デザイン料など、所得税法で定められた報酬が対象です。対象かどうかは個別に確認してください。"),("消費税はどう扱いますか？","請求書で報酬と消費税が区分されていれば、報酬本体のみが対象になります。本ツールはその前提です。"),("正式な金額として使えますか？","目安です。実際の処理は国税庁の案内や税理士にご確認ください。")],
"hiwari":[("日割りの計算方法は決まっていますか？","契約ごとに異なります。その月の実日数で割る方法のほか、30日固定で割る方法もあります。"),("端数はどう処理しますか？","本ツールは四捨五入です。契約書や社内ルールに従ってください。")],
})

SALES += [
 dict(slug="chakuchi", title="月末の売上着地見込み計算", desc="月の途中の売上と経過営業日から、月末の着地見込みと目標との差を予測。",
  body='<label>現在までの売上(円)<input id="n" type="number" value="1500000"></label><label>経過した営業日数<input id="e" type="number" value="9"></label><label>その月の営業日数(合計)<input id="t" type="number" value="20"></label><label>月間目標(円)<input id="g" type="number" value="3500000"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const n=+$("n").value,e=+$("e").value,t=+$("t").value,g=+$("g").value;
if(!(e>0&&t>=e)){$("r").textContent="営業日数を確認してください";return}
const pace=n/e,fc=pace*t;
$("r").innerHTML=`1営業日あたり: ${f$(pace)}円<br>着地見込み: <b>${f$(fc)}円</b><br>目標との差: <b>${fc>=g?"+":"-"}${f$(Math.abs(fc-g))}円</b>(達成見込み ${g?(fc/g*100).toFixed(1):0}%)`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="現在のペースが月末まで続いた場合の売上を予測します。月末に売上が集中する業種では、実際の着地と差が出ることがあります。目標との差は、追加で必要な売上の目安として使えます。"),
 dict(slug="churn", title="解約率と平均継続期間の計算", desc="月間解約率から平均継続期間と、解約を減らした場合の効果を計算。",
  body='<label>月初の顧客数<input id="s" type="number" value="200"></label><label>当月の解約数<input id="c" type="number" value="6"></label><label>月額単価(円)<input id="p" type="number" value="5000"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const s=+$("s").value,c=+$("c").value,p=+$("p").value;
if(!(s>0&&c>0)){$("r").textContent="顧客数・解約数は0より大きい値を入力";return}
const r=c/s;
$("r").innerHTML=`月間解約率: <b>${(r*100).toFixed(2)}%</b><br>平均継続期間: <b>${(1/r).toFixed(1)}か月</b><br>1顧客あたりの売上総額(目安): <b>${f$(p/r)}円</b><br>年間の継続率(目安): ${(Math.pow(1-r,12)*100).toFixed(1)}%`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="サブスクリプションや保守契約など、継続課金型の事業で使う指標です。平均継続期間は、解約率が一定と仮定した場合の目安で、実際の分布とは異なる場合があります。"),
 dict(slug="tesuryo", title="販売手数料の手取り・必要売価の計算", desc="プラットフォーム手数料率から、手取り額と、手取りを確保するための売価を計算。",
  body='<label>売価(円)<input id="p" type="number" value="3000"></label><label>手数料率(%)<input id="r" type="number" value="22"></label><label>手取りの希望額(円)<input id="w" type="number" value="3000"></label><div class="res" id="o"></div>',
  js=F+'''function f(){const p=+$("p").value,r=+$("r").value/100,w=+$("w").value;
$("o").innerHTML=r<1?`手数料: <b>${f$(p*r)}円</b><br>手取り額: <b>${f$(p*(1-r))}円</b><br>手取り${f$(w)}円にするための売価: <b>${f$(w/(1-r))}円</b>`:"手数料率を確認"}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="フリマ、スキルマーケット、ECモールなどの販売手数料を差し引いた手取りを計算します。手数料率は各サービスの最新の規約を確認して入力してください。決済手数料や消費税の扱いは、サービスにより異なります。"),
]
SALES_FAQ.update({
"chakuchi":[("着地見込みの計算方法は？","現在の1営業日あたりの売上に、その月の営業日数をかけた値です。ペースが一定という仮定の目安です。"),("月末に売上が集中する場合は？","月前半のペースだと過小になるため、過去の月の推移も併せて確認してください。")],
"churn":[("解約率とは？","月初の顧客数のうち、その月に解約した割合です。"),("平均継続期間の求め方は？","1÷月間解約率です。解約率が2%なら、平均で50か月続く計算になります。")],
"tesuryo":[("手数料率はどこで確認しますか？","各サービスの料金ページや規約に記載があります。変更されることがあるため、最新の情報を確認してください。"),("手取りを確保する売価の求め方は？","希望手取り額÷(1−手数料率)で計算します。")],
})

SALES += [
 dict(slug="nebiki-jogen", title="値引き上限の計算(最低粗利率を守る)", desc="定価・原価・最低粗利率から、値引きできる上限額と上限率を計算。",
  body='<label>定価(円)<input id="p" type="number" value="100000"></label><label>原価(円)<input id="c" type="number" value="60000"></label><label>守りたい最低粗利率(%)<input id="g" type="number" value="25"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const p=+$("p").value,c=+$("c").value,g=+$("g").value/100;
if(g>=1){$("r").textContent="粗利率は100%未満で入力";return}
const floor=c/(1-g),d=p-floor;
$("r").innerHTML=d>0?`値引き後の最低売価: <b>${f$(floor)}円</b><br>値引き上限額: <b>${f$(d)}円</b><br>値引き上限率: <b>${(d/p*100).toFixed(1)}%</b>`:`<b>定価のままでも粗利率${(g*100).toFixed(0)}%を下回ります</b>(最低売価 ${f$(floor)}円)`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="商談で値引きを求められたときの、守るべきラインを計算します。最低粗利率は、社内の基準や、事業の固定費をまかなえる水準をもとに決めてください。"),
 dict(slug="nengaku", title="年額プランの割引率・月額換算の計算", desc="月額料金と年額料金から、年額プランの割引率と実質月額を計算。",
  body='<label>月額プランの料金(円)<input id="m" type="number" value="3000"></label><label>年額プランの料金(円)<input id="y" type="number" value="30000"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const m=+$("m").value,y=+$("y").value;const full=m*12;
$("r").innerHTML=full>0?`月額プランの年間合計: ${f$(full)}円<br>年額プランの実質月額: <b>${f$(y/12)}円</b><br>割引額: <b>${f$(full-y)}円</b>(<b>${((full-y)/full*100).toFixed(1)}%</b>引き)<br>無料になる月数の目安: <b>${m>0?((full-y)/m).toFixed(1):0}か月分</b>`:"月額を入力"}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="サブスクリプションの年額プランを設定する際の、割引率の確認に使えます。年額払いは解約率の低下や資金繰りの面で利点がありますが、割引の水準は事業ごとに検討してください。"),
 dict(slug="shodan-value", title="1商談・1架電あたりの期待値の計算", desc="平均受注単価と成約率から、1商談・1アポ・1架電あたりの期待売上を計算。",
  body='<label>平均受注単価(円)<input id="u" type="number" value="300000"></label><label>商談→受注の成約率(%)<input id="c" type="number" value="25"></label><label>架電→アポの獲得率(%)<input id="a" type="number" value="3"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const u=+$("u").value,c=+$("c").value/100,a=+$("a").value/100;
const s=u*c;
$("r").innerHTML=`1商談あたりの期待売上: <b>${f$(s)}円</b><br>1アポあたりの期待売上: <b>${f$(s)}円</b><br>1架電あたりの期待売上: <b>${f$(s*a)}円</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="営業活動1件あたりの平均的な価値を計算します。営業コストや、外注の営業代行の費用が妥当かを判断する目安になります。実績の平均値が安定している場合に有効です。"),
]
SALES_FAQ.update({
"nebiki-jogen":[("値引き上限はどう求めますか？","原価÷(1−最低粗利率)を最低売価とし、定価との差を値引き上限とします。"),("最低粗利率はどう決めますか？","固定費をまかない、利益が残る水準で、社内の基準があればそれに従います。")],
"nengaku":[("年額プランの割引はどのくらいが一般的ですか？","事業や業界で異なります。月額の2〜3か月分を割り引く例が見られますが、一律ではありません。"),("解約や返金の扱いは？","本ツールでは扱いません。契約や規約で別途ご確認ください。")],
"shodan-value":[("期待売上とは？","平均受注単価に成約率をかけた、1件あたりの平均的な売上の見込みです。1件ごとの実際の売上ではありません。"),("営業代行の費用の判断に使えますか？","1架電や1アポの期待売上と、費用を比べる目安になります。実績の数が少ない場合は、誤差が大きくなります。")],
})

SALES += [
 dict(slug="buai", title="歩合・インセンティブ報酬の計算", desc="基本給・売上・歩合率から総支給額の目安を計算。ノルマ超過分だけ高い率を適用する形にも対応。",
  body='<label>基本給(円)<input id="b" type="number" value="250000"></label><label>月間売上(円)<input id="s" type="number" value="4000000"></label><label>歩合率(%)<input id="r" type="number" value="3"></label><label>ノルマ(円・これを超えた分に高い率)<input id="q" type="number" value="3000000"></label><label>ノルマ超過分の歩合率(%)<input id="h" type="number" value="5"></label><div class="res" id="o"></div>',
  js=F+'''function f(){const b=+$("b").value,s=+$("s").value,r=+$("r").value/100,q=+$("q").value,h=+$("h").value/100;
const base=Math.min(s,q)*r,over=Math.max(s-q,0)*h;
$("o").innerHTML=`ノルマ内の歩合: ${f$(base)}円<br>ノルマ超過分の歩合: ${f$(over)}円<br>歩合の合計: <b>${f$(base+over)}円</b><br>総支給額(額面・目安): <b>${f$(b+base+over)}円</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="営業職の報酬制度を試算するツールです。ノルマの範囲内と超過分で歩合率を分けた設計を例にしています。実際の制度や、社会保険料・税金を引いた手取りは、会社の規程や専門家にご確認ください。"),
 dict(slug="kakeritsu", title="掛け率・卸価格(上代・下代)の計算", desc="上代(定価)と掛け率から下代(卸価格)を、また下代と上代から掛け率を計算。",
  body='<label>上代・定価(円)<input id="u" type="number" value="10000"></label><label>掛け率(%)<input id="k" type="number" value="60"></label><label>下代・仕入れ値から掛け率を逆算(円)<input id="d" type="number" value="6500"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const u=+$("u").value,k=+$("k").value/100,d=+$("d").value;
$("r").innerHTML=`掛け率${(k*100).toFixed(0)}%の下代: <b>${f$(u*k)}円</b>(粗利 ${f$(u*(1-k))}円)<br>下代${f$(d)}円の掛け率: <b>${u?(d/u*100).toFixed(1):0}%</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="卸売や小売の価格設定で使う掛け率を計算します。上代に掛け率をかけたものが下代で、掛け率が低いほど売り手の仕入れ値が下がり、粗利が増えます。"),
 dict(slug="kyakusu", title="売上目標に必要な客数・客単価の逆算", desc="売上=客数×客単価×来店頻度の関係から、目標に必要な客数や客単価を逆算。",
  body='<label>月間売上目標(円)<input id="t" type="number" value="1500000"></label><label>客単価(円)<input id="u" type="number" value="3000"></label><label>1人あたりの月間利用回数<input id="n" type="number" value="1.5"></label><label>現在の客数(人)<input id="c" type="number" value="250"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const t=+$("t").value,u=+$("u").value,n=+$("n").value,c=+$("c").value;
if(!(u>0&&n>0)){$("r").textContent="客単価・利用回数は0より大きい値を入力";return}
const need=Math.ceil(t/(u*n));
$("r").innerHTML=`必要な客数: <b>${need.toLocaleString()}人</b><br>現在の客数との差: <b>${need-c>0?"+":""}${(need-c).toLocaleString()}人</b><br>現在の客数のままなら、必要な客単価: <b>${c>0?f$(t/(c*n)):"-"}円</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="売上を客数・客単価・利用回数に分解して、どこを伸ばすかを考えるためのツールです。店舗や定期サービスの売上計画に使えます。新規客の獲得か客単価の向上かの判断材料にしてください。"),
]
SALES_FAQ.update({
"buai":[("歩合の仕組みはこの形だけですか？","いいえ。完全歩合や固定のみなど様々です。このツールは、ノルマの前後で率を分ける例を試算するものです。"),("手取りも分かりますか？","いいえ。額面の目安のみです。社会保険料や税金は含まれません。")],
"kakeritsu":[("上代と下代とは？","上代は店頭で売る定価、下代は卸や仕入れの価格です。掛け率は、上代に対する下代の割合です。"),("掛け率の相場は？","商品や業界によって大きく異なります。取引先との交渉や契約で決まります。")],
"kyakusu":[("客単価とは？","1回の購入で、1人のお客さまが払う平均金額です。売上を客数で割って求めます。"),("客数と客単価のどちらを伸ばすべきですか？","新規集客のコストと、単価を上げる施策のしやすさを比べて判断します。本ツールで両方の必要水準を見比べられます。")],
})

SALES += [
 dict(slug="seicho", title="前年比・年平均成長率(CAGR)の計算", desc="前年と今年の売上から前年比を、複数年の売上から年平均成長率(CAGR)を計算。",
  body='<label>前年の売上(円)<input id="a" type="number" value="12000000"></label><label>今年の売上(円)<input id="b" type="number" value="14400000"></label><label>数年前の売上(円)<input id="s" type="number" value="8000000"></label><label>今年までの年数<input id="y" type="number" value="3"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const a=+$("a").value,b=+$("b").value,s=+$("s").value,y=+$("y").value;
const yoy=a>0?(b-a)/a*100:NaN,cagr=s>0&&y>0?(Math.pow(b/s,1/y)-1)*100:NaN;
$("r").innerHTML=`前年比: <b>${isNaN(yoy)?"-":(yoy>=0?"+":"")+yoy.toFixed(1)+"%"}</b>(増減額 ${f$(b-a)}円)<br>${y}年間の年平均成長率(CAGR): <b>${isNaN(cagr)?"-":(cagr>=0?"+":"")+cagr.toFixed(1)+"%"}</b>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="売上や顧客数の伸びを、前年比と年平均成長率で見ます。年平均成長率は、複数年の変化を1年あたりに均した値で、年ごとの波が大きい場合は、実態とずれることがあります。"),
 dict(slug="keiyaku-kigen", title="契約満了日・更新期限の計算", desc="契約開始日と契約期間(月数)から満了日と、更新連絡の期限日を計算。",
  body='<label>契約開始日<input id="a" type="date"></label><label>契約期間(か月)<input id="n" type="number" value="12"></label><label>更新連絡は満了の何日前までか<input id="d" type="number" value="30"></label><div class="res" id="r"></div>',
  js='''$("a").value=new Date().toISOString().slice(0,10);
const W=["日","月","火","水","木","金","土"];const fmt=d=>`${d.getFullYear()}年${d.getMonth()+1}月${d.getDate()}日(${W[d.getDay()]})`;
function f(){const s=new Date($("a").value),n=+$("n").value,dd=+$("d").value;if(isNaN(s)||!(n>=1)){$("r").textContent="入力を確認";return}
const tm=s.getMonth()+n,ty=s.getFullYear()+Math.floor(tm/12),mo=((tm%12)+12)%12;const last=new Date(ty,mo+1,0).getDate();
const end=new Date(ty,mo,Math.min(s.getDate(),last));end.setDate(end.getDate()-1);
const notice=new Date(end);notice.setDate(notice.getDate()-dd);
$("r").innerHTML=`満了日: <b>${fmt(end)}</b><br>更新連絡の期限: <b>${fmt(notice)}</b><br><small>※開始日の応当日の前日を満了日としています。契約書の定めが優先されます。</small>`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="契約の満了日と、更新の連絡をいつまでにすべきかを確認できます。「開始日の1年後の前日」を満了日とする一般的な数え方で計算しています。実際の期間は、契約書の定めを必ず確認してください。"),
 dict(slug="hitsuyo-uriage", title="目標利益に必要な売上高の計算", desc="固定費・変動費率・目標利益から、達成に必要な売上高を計算。",
  body='<label>固定費(円/月)<input id="f" type="number" value="800000"></label><label>変動費率(%)<input id="v" type="number" value="40"></label><label>目標利益(円/月)<input id="p" type="number" value="400000"></label><div class="res" id="r"></div>',
  js=F+'''function f(){const fx=+$("f").value,v=+$("v").value/100,p=+$("p").value;
if(v>=1){$("r").textContent="変動費率は100%未満で入力";return}
const rev=(fx+p)/(1-v);
$("r").innerHTML=`必要な売上高: <b>${f$(rev)}円</b><br>損益分岐点の売上高: ${f$(fx/(1-v))}円<br>限界利益率: ${((1-v)*100).toFixed(1)}%`}
document.querySelectorAll("input").forEach(e=>e.oninput=f);f();''',
  text="固定費と変動費率が分かっているときに、希望する利益を出すために必要な売上を逆算します。損益分岐点は利益ゼロの売上、ここでは目標利益を加えた売上を求めています。"),
]
SALES_FAQ.update({
"seicho":[("前年比の計算式は？","(今年−前年)÷前年×100です。マイナスなら減少です。"),("CAGRとは？","複数年にわたる成長を、毎年同じ率で伸びたと仮定した場合の、1年あたりの成長率です。"),("年数の数え方は？","最初の年から今年までの、間隔の年数です。3年前の売上と今年なら、3年です。")],
"keiyaku-kigen":[("満了日の数え方は？","開始日から契約期間のあと、その応当日の前日までとしています。例: 4月1日から12か月なら、翌年3月31日です。"),("月末開始の場合は？","応当日がない月は、その月の末日に合わせます。")],
"hitsuyo-uriage":[("変動費率とは？","売上に対する変動費(仕入れ・外注費など)の割合です。"),("損益分岐点との違いは？","損益分岐点は利益ゼロの売上です。本ツールは、さらに目標利益を出すための売上を求めます。")],
})
