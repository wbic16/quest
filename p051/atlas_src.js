// Single source of truth for the formal-system atlas. gen_atlas.py turns it into atlas_gen.tex; index.html and atlas.html render it directly.
// Markup: $...$ inline TeX math (macros \R \C \N \Z \Q \Hq \Oc \imp \nt \bo{}); _text_ = emphasis; **text** = bold;
// [[id]] = reference to another structure by node id (rendered as its name, clickable on the web).
// A comment starting with "!!" is new since the last turn (house rule: shown in blue until read).
// Style: summary (rendered as "Definition"), symbols, definitions and axioms follow only the path drawn in the tree; alternative constructions go in the comments.
// comments: general remarks; modelcomments: remarks about the models of the box (rendered under "Models").
// featured: 1-3 canonical or interesting example models shown as red boxes on the tree when the box is clicked: "m:<model id>", "f:<family>:<node id>", or a plain label.
const ATLAS_SRC = {
fs: {
 featured: ["f:fs:pa", "f:fs:zf"],
 name: "Formal Systems",
 summary: "A formal system is an alphabet together with decidable rules saying which strings are well-formed formulas, which formulas are axioms, and how theorems follow from theorems. Its symbols, each with the sorts of its inputs and of its output, form its _signature_, which is what the arrows of the tree enlarge when they add symbols.",
 symbols: "An alphabet $\\Sigma$; strings are finite sequences in $\\Sigma^*$.",
 definitions: "Signature: the list of the function symbols of the formal system, each with its input sorts and its output sort. If these input and output variables are interpreted as elements of sets, then a sort names a set that elements belong to, and the truth values $\\{0,1\\}$ count as a sort. Every symbol is a function symbol in this sense: a constant is a function symbol with no inputs ($0$ in arithmetic, $e$ in a group); a relation symbol is one with output sort $\\{0,1\\}$ ($<\\colon\\N\\times\\N\\to\\{0,1\\}$, the $\\{0,1\\}$-valued functions of [[rel]]); the logical symbols are function symbols on the sort $\\{0,1\\}$, $\\nt\\colon\\{0,1\\}\\to\\{0,1\\}$, $\\lor\\colon\\{0,1\\}\\times\\{0,1\\}\\to\\{0,1\\}$, and equality $=\\colon S\\times S\\to\\{0,1\\}$ for each sort $S$; a quantifier takes a predicate and returns a truth value, $\\forall_S\\colon(S\\to\\{0,1\\})\\to\\{0,1\\}$, the one higher-order entry. The signature of [[pc]] is $\\nt$ and $\\lor$ (the brackets are punctuation), and each box above it adds to the signature exactly what its Added-symbols box lists; arrows that add symbols enlarge the signature, arrows that add axioms keep it. Language: the alphabet with the formation rules, which are the typing rules of the signature ([[lang]]). Well-formed formulas (WFFs): a decidable subset of $\\Sigma^*$. Axioms: a decidable subset of the WFFs. Rules of inference: finitely many decidable relations (premises $\\Rightarrow$ conclusion). A proof is a finite sequence of WFFs each of which is an axiom or follows from earlier ones by a rule; a theorem is the last line of a proof.",
 axioms: [
  "None. A formal system is the template that every other structure instantiates; its axioms are part of its data."
 ],
 theorems: [
  "Every proof is finite, so a theorem of an infinite axiom set follows from finitely many of its axioms.",
  "The set of theorems is recursively enumerable: run all proofs in order of length.",
  "Gödel (1931): a consistent formal system whose theorems are effectively enumerable and which can express enough arithmetic (the precise hypothesis is that it interprets [[rq]]) is incomplete: some sentence is neither provable nor refutable. Incompleteness and undecidability are different properties; such a system is also undecidable, but a decidable system can be incomplete."
 ],
 comments: [
  "A _theory_ ([[th]]) is an equivalence class of formal systems; the equivalence (each system proves the other's axioms, after a translation of symbols whose two directions undo each other) is defined in the [[th]] entry. Every box in the tree is a theory. A _mathematical structure_ ([[struct]]) is a set with operations, relations or a topology on its elements; the models of a theory are the mathematical structures that satisfy its axioms, and every red box is one.",
  "Theoremhood is semi-decidable (enumerate all proofs) but in general not decidable.",
  "Consistency cannot yet be defined: it needs a negation, which first appears in [[pc]].","Programrs and logicians use the word _signature_ slightly differently. In programming a function's signature is its name with the types of its inputs and of its output (`add: int × int → int`); in logic a signature lists the non-logical symbols with their arities, the logical symbols being shared by every system with the same logic and left out, and sorts appearing only in many-sorted logic. This atlas uses a merger, the programr's form applied to every symbol, logical ones included; it is harmless, and it makes the logic boxes formal systems with small signatures. MLISP's signature is one-sorted: $0\\colon{}\\to T$, $a,b\\colon T\\to T$, $c\\colon T\\times T\\to T$, $d\\colon T\\times T\\times T\\to T$ on the sort $T$ of binary trees, with $i,j,k$ variables of sort $T$.",
  "The strings of any formal system form the free monoid on $\\Sigma$ ([[mon]]). A system whose rules all say \"replace substring $u$ by $v$\" is a semi-Thue system; its theorem problem is the word problem for monoids, one of the first undecidability results in algebra (Post 1947, Markov 1947), a decade after Church and Turing showed the undecidability of first-order logic and of the halting problem."
 ],
 lean: {
  code: "-- Lean's own kernel is the formal system: terms of the Calculus of Inductive Constructions.\n-- First-order formal systems as *objects* of study:\nstructure FirstOrder.Language where\n  Functions : ℕ → Type u      -- function symbols by arity\n  Relations : ℕ → Type v      -- relation symbols by arity\ninductive FirstOrder.Language.Term (L : Language) (α : Type u') : Type _   -- terms\ninductive FirstOrder.Language.BoundedFormula (L : Language) (α : Type u') : ℕ → Type _  -- formulas",
  notes: [
   "There is no class \"formal system\" in Mathlib because Lean itself is one: a proof is a term checked by the kernel, the alphabet and formation rules are Lean's syntax, and checking a given proof is type checking, which is decidable; whether a statement has some proof (theoremhood) is a different question, semi-decidable at best, and Lean does not answer it. The root of this tree is therefore Lean's meta-level. What Mathlib does formalize is the *object-level* notion: `FirstOrder.Language` with terms, formulas, theories (`Theory L := Set (Sentence L)`) and a proof system given through satisfaction and the completeness theorem (`Mathlib/ModelTheory`).",
   "Decidability of the syntax, the atlas's requirement, is not automatic: `Term` and `BoundedFormula` are inductive types, so a formula is well-formed by construction, but deciding equality of formulas or parsing a string into one needs an effective presentation of the language (symbol types `L.Functions n`, `L.Relations n` that are countable with decidable equality), which `FirstOrder.Language` does not require; the atlas's \"decidable rules\" are this extra hypothesis. Gödel's incompleteness for the object theories is not yet in Mathlib."
  ],
  diff: "The atlas treats a formal system as data (alphabet, WFFs, axioms, rules) with theorems as derivable strings; Lean has no such class and instead is the formal system, so the entry's `Formal Systems` box corresponds to the trusted kernel rather than to any Mathlib declaration. Mathlib's object-level languages have no rules of inference at all: a sentence follows from a theory iff it holds in all models (semantic consequence, `Theory.ModelsBoundedFormula`, written `T ⊨ φ`), and completeness is what makes this equal to provability."
 }
},
pc: {
 featured: ["m:bool2"],
 name: "Propositional Calculus",
 summary: "The propositional calculus is the formal system of truth-functional reasoning: negation, disjunction and brackets, four axioms, and the rules of substitution and modus ponens.",
 symbols: "$\\nt$, $\\lor$, $[\\,$, $\\,]$ and a countable supply of variables $x,y,z,\\dots$",
 definitions: "WFFs: a variable; $\\bo{\\nt S}$ and $\\bo{S\\lor T}$ for WFFs $S,T$; nothing else. Abbreviations: $S\\imp T:=\\bo{\\bo{\\nt S}\\lor T}$, $S\\land T:=\\nt\\bo{\\bo{\\nt S}\\lor\\bo{\\nt T}}$, $S\\Leftrightarrow T:=\\bo{S\\imp T}\\land\\bo{T\\imp S}$.",
 axioms: [
  "$\\bo{\\bo{x\\lor x}\\imp x}$",
  "$\\bo{x\\imp\\bo{x\\lor y}}$",
  "$\\bo{\\bo{x\\lor y}\\imp\\bo{y\\lor x}}$",
  "$\\bo{\\bo{x\\imp y}\\imp\\bo{\\bo{z\\lor x}\\imp\\bo{z\\lor y}}}$",
  "Rules: _substitution_ (replace a variable in a theorem by any WFF) and _modus ponens_ (from $\\bo{S\\imp T}$ and $S$ infer $T$)."
 ],
 theorems: [
  "$x\\imp x$ (identity); $x\\lor\\nt x$ (excluded middle).",
  "$\\nt\\nt x\\imp x$ and $x\\imp\\nt\\nt x$ (double negation).",
  "$\\bo{x\\imp y}\\imp\\bo{\\nt y\\imp\\nt x}$ (contraposition); $\\bo{x\\imp y}\\land\\bo{y\\imp z}\\imp\\bo{x\\imp z}$ (syllogism).",
  "De Morgan: $\\nt\\bo{x\\lor y}\\Leftrightarrow\\bo{\\nt x\\land\\nt y}$ and $\\nt\\bo{x\\land y}\\Leftrightarrow\\bo{\\nt x\\lor\\nt y}$.",
  "Deduction theorem: if $T$ is provable from the hypothesis $S$, then $S\\imp T$ is provable outright (with the hypothesis treated as a fixed formula: the substitution rule may be applied to theorems but not inside the undischarged hypothesis, otherwise $q$ would follow from $p$).",
  "Completeness and decidability: a WFF is a theorem iff it is a tautology, which truth tables decide (Post 1921)."
 ],
 comments: [
  "Consistent, and complete in two senses: _semantically_ (a WFF is a theorem iff it is a tautology; Post 1921), hence decidable by truth tables; and _Post-complete_ (adding any unprovable WFF as an axiom makes every WFF provable). It is **not** negation-complete: neither $x$ nor $\\bo{\\nt x}$ is a theorem.",
  "The four axioms are independent (Bernays 1926); Whitehead and Russell's fifth, associativity, is derivable and was dropped.",
  "**Minimalist presentation** (Nicod 1917, reverse Polish notation). Symbols: the Sheffer stroke $|$ and variables. WFFs: a variable, or $ST|$ for WFFs $S,T$ (unique readability, no brackets). One axiom, `pqr||ttt||sq|ps|ps|||||` (eleven strokes, the minimum; the block $ttt||$ is \"true\"). Rules: substitution, and from $P$ and $PRQ||$ infer $Q$. Abbreviations $\\nt S:=SS|$, $S\\lor T:=SS|TT||$. Same theorems, hence the same structure; description length is traded for proof length ($p\\imp p$ takes dozens of lines here, three from the four axioms).",
  "The WFFs modulo provable equivalence form the free Boolean algebra on the variables ([[ba]]): the construction arrow to that box is the bridge from the logical to the relational branch.",
  "No meaning is attached to any symbol; whatever \"not\" and \"or\" mean is a consequence of the axioms."
 ],
 modelcomments: [
  "This calculus is often called \"Boolean algebra\". Properly, a Boolean algebra is an _algebraic_ structure $(B,\\land,\\lor,\\neg,0,1)$ (Huntington 1904), any of which can serve as an algebra of truth values for this calculus; the two-element one, $\\mathbb B_2$, is the standard model, and WFFs modulo provable equivalence form the free Boolean algebra."
 ],
 lean: {
  code: "-- Propositions are types; the connectives are inductive types in Lean's core:\ninductive Or (a b : Prop) : Prop | inl (h : a) : Or a b | inr (h : b) : Or a b\ndef Not (a : Prop) : Prop := a → False\n-- Classical reasoning is an axiom, and truth tables are the type Bool:\naxiom Classical.choice {α : Sort u} : Nonempty α → α     -- from which em : ∀ p, p ∨ ¬p\ninstance : BooleanAlgebra Bool := ...\ninstance : BooleanAlgebra Prop := ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted fields, bodies or proofs, and a question mark marks a name not verified against Mathlib.",
   "Lean's logic is natural deduction in a dependent type theory, not a Hilbert system: there are no axiom schemata and no substitution rule; `modus ponens` is function application, and the atlas's four axioms are theorems (`or_self`, `Or.inl`, `Or.comm`, `Or.imp_left`). Excluded middle is not primitive: it is derived from `Classical.choice` (Diaconescu's argument), and Mathlib uses it freely through the `classical` tactic.",
   "The semantics of this entry, truth tables, is the type `Bool` with `&&`, `||`, `!`, and the `decide` tactic evaluates any decidable proposition; the algebraic side is the `BooleanAlgebra` instances on `Bool` and on `Prop`, which are also the two-element and the Lindenbaum-like models of this atlas. Tautology checking is the `tauto` tactic; `itauto` is the intuitionistic version."
  ],
  diff: "Three differences. Lean's propositional logic is intuitionistic at the core, with excluded middle added as a consequence of choice, whereas the atlas's calculus is classical by its axioms. Lean's connectives are primitive `∧`, `∨`, `→`, `¬`, `↔` rather than the atlas's minimal `∼`, `∨`; Nicod's single stroke is a curiosity there. And the atlas's derivations are strings; in Lean a proof is a term and is checked, not searched."
 }
},
lpc: {
 featured: ["f:lpc:rand", "f:lpc:nlt"],
 name: "First-Order Logic",
 summary: "First-order logic without equality (the lower predicate calculus): the propositional calculus plus individual variables, predicate symbols and the universal quantifier.",
 symbols: "Individual variables $a,b,c,\\dots$; the quantifier $\\forall$; parentheses and comma; predicate symbols $A,B,\\dots$ of each arity; in applied versions, constant and function symbols.",
 definitions: "Terms: variables, constants, $f(t_1,\\dots,t_n)$. Atomic WFFs: $P(t_1,\\dots,t_n)$. WFFs: atomic; $\\bo{\\nt S}$, $\\bo{S\\lor T}$; $(\\forall a)S$. Free and bound occurrences; $t$ is _free for_ $a$ in $A$ if no variable of $t$ gets captured. $(\\exists a)S:=\\nt(\\forall a)\\bo{\\nt S}$.",
 axioms: [
  "The four propositional axioms, as schemata over WFFs.",
  "$\\bo{(\\forall a)A(a)}\\imp A(t)$ for any term $t$ free for $a$ in $A$.",
  "$\\bo{(\\forall a)\\bo{A\\lor B(a)}}\\imp\\bo{A\\lor(\\forall a)B(a)}$ where $a$ is not free in $A$.",
  "Rules: modus ponens; _generalization_ (from a theorem $A$ infer $(\\forall a)A$)."
 ],
 theorems: [
  "$(\\forall a)A(a)\\imp(\\exists a)A(a)$ (domains are nonempty); $\\nt(\\forall a)A\\Leftrightarrow(\\exists a)\\nt A$.",
  "$(\\forall a)\\bo{A\\land B}\\Leftrightarrow\\bo{(\\forall a)A\\land(\\forall a)B}$; $(\\exists a)\\bo{A\\lor B}\\Leftrightarrow\\bo{(\\exists a)A\\lor(\\exists a)B}$.",
  "$(\\exists a)(\\forall b)A\\imp(\\forall b)(\\exists a)A$ but not conversely.",
  "Prenex normal form: every WFF is equivalent to one with all quantifiers in front.",
  "Deduction theorem (for closed hypotheses) and the rule of generalization on constants: if $A(c)$ is provable for a constant $c$ not in the axioms, so is $(\\forall a)A(a)$.",
  "Completeness (Gödel 1929): provable iff true in every structure; hence compactness."
 ],
 comments: [
  "Undecidable as soon as one binary predicate symbol is present (Church, Turing 1936); the monadic fragment is decidable.",
  "Equality is not definable in this language, which is why the next box exists."
 ],
 lean: {
  code: "inductive FirstOrder.Language.BoundedFormula (L : Language) (α : Type u') : ℕ → Type _\n  | falsum {n} : BoundedFormula n\n  | equal {n} (t₁ t₂ : L.Term (α ⊕ Fin n)) : BoundedFormula n\n  | rel {n l} (R : L.Relations l) (ts : Fin l → L.Term (α ⊕ Fin n)) : BoundedFormula n\n  | imp {n} (f₁ f₂ : BoundedFormula n) : BoundedFormula n\n  | all {n} (f : BoundedFormula (n + 1)) : BoundedFormula n\n-- satisfaction:  M ⊨ φ   (Language.Structure.Realize);  T ⊨ φ  for theories",
  notes: [
   "Mathlib's first-order logic is an object theory inside Lean: formulas are an inductive type indexed by the number of bound variables (de Bruijn indices, so capture is impossible by construction and \"free for\" never arises), with `⊥`, `=`, relation symbols, `→` and `∀` as primitives and the other connectives defined. Semantics is `Realize` by structural recursion, exactly Tarski's definition of the entry [[mod]]; there is no separate proof calculus: provability is defined as semantic consequence and the completeness theorem (`Theory.IsSatisfiable`, compactness via ultraproducts in `Mathlib/ModelTheory/Satisfiability`) shows this agrees with any sound and complete calculus.",
   "Lean's own quantifiers `∀ x : α, P x` are dependent function types; generalization is `fun x => ...` and instantiation is application; both this entry's quantifier axioms are theorems of the core (`forall_imp`, `not_forall`)."
  ],
  diff: "The atlas separates first-order logic without equality from the version with equality; Mathlib's `BoundedFormula` has equality built in from the start, so the two boxes collapse into one there. The atlas's Hilbert-style axioms and rule of generalization have no counterpart: Mathlib defines consequence semantically. And the atlas's variables are named; Mathlib's bound variables are numbered, the standard trick of formalization."
 }
},
lpce: {
 featured: ["f:lpce:qlt"],
 name: "First-Order Logic with =",
 summary: "First-order logic with equality: first-order logic plus one distinguished binary predicate and its two axioms, reflexivity and substitutivity. Every structure above inherits these axioms and rules.",
 symbols: "The binary predicate $=$, written infix.",
 definitions: "Atomic WFFs now include $s=t$. $s\\ne t:=\\nt\\bo{s=t}$; $(\\exists!\\,a)A(a):=(\\exists a)\\bo{A(a)\\land(\\forall b)\\bo{A(b)\\imp b=a}}$.",
 axioms: [
  "$a=a$",
  "$a=b\\imp\\bo{A(a)\\imp A(b)}$ for every WFF $A$ (substitutivity)."
 ],
 theorems: [
  "$a=b\\imp b=a$ (symmetry): substitute in $A(x):=\\bo{x=a}$ using $a=a$.",
  "$\\bo{a=b}\\land\\bo{b=c}\\imp a=c$ (transitivity): substitute $c$ for $b$ in $a=b$.",
  "$a=b\\imp f(a)=f(b)$ for every function symbol, and $=$ is a congruence for every relation symbol.",
  "$(\\exists!\\,a)A(a)\\land A(b)\\land A(c)\\imp b=c$: unique existence licenses the definition of new function symbols (conservatively)."
 ],
 comments: [
  "Undecidable in general; the pure theory of equality (no other predicates) is decidable.",
  "\"The logical axioms and rules\" in the entries above means the axioms and rules of this box."
 ],
 modelcomments: [
  "Complete for _normal_ models, those in which $=$ is identity (Gödel); a model where $=$ is only a congruence can be quotiented to a normal one."
 ],
 lean: {
  code: "-- Equality in Lean's core is an inductive family with one constructor:\ninductive Eq {α : Sort u} : α → α → Prop | refl (a : α) : Eq a a\ntheorem Eq.subst {motive : α → Prop} (h : a = b) (h₁ : motive a) : motive b   -- the eliminator\n-- In Mathlib's object-level logic:  BoundedFormula.equal t₁ t₂,  written  t₁ =' t₂",
  notes: [
   "This entry's two axioms are exactly Lean's definition of equality: `Eq.refl` is reflexivity and `Eq.subst` (the recursor of the inductive family) is substitutivity for every predicate. Symmetry and transitivity are then the theorems `Eq.symm` and `Eq.trans`, proved by substitution just as in this entry's key theorems; `congrArg` is the congruence for function symbols. The minimal axiomatization of this atlas is the one Lean uses.",
   "`∃!` is `ExistsUnique`; definitions by unique existence use `Classical.choose` with `Classical.choose_spec`, or `Exists.choose`. At the object level, `Mathlib.ModelTheory` includes equality among the atomic formulas and its structures interpret `=` as identity (the normal models of the entry)."
  ],
  diff: "Lean's `Eq` lives in `Prop` for every type, so there is one equality per type rather than one binary predicate; and because propositions are proof-irrelevant, `a = b` has at most one proof. Both are invisible to ordinary mathematics. The atlas's remark that non-normal models exist (equality as a congruence) has no Lean analogue: `Eq` is always identity, and quotient types (`Quotient`, `Setoid`) are the device by which a congruence becomes a genuine equality."
 }
},
mg: {
 featured: ["m:rps", "f:mg:free"],
 name: "Magmas",
 summary: "A magma is a set with a binary operation and no axioms at all: the operation may fail to be associative, commutative, or to have an identity. It is the bare minimum of algebra, the theory of one binary function symbol.",
 symbols: "Binary $\\circ$.",
 definitions: "Commutative ($a\\circ b=b\\circ a$); idempotent ($a\\circ a=a$); identity element ($e\\circ a=a\\circ e=a$); submagma (a subset closed under $\\circ$); homomorphism (a map $f$ with $f(a\\circ b)=f(a)\\circ f(b)$); quotient (the magma of classes of a congruence, an equivalence relation compatible with $\\circ$). Free magma on $X$: all fully bracketed words (binary trees with leaves in $X$) under juxtaposition. Quasigroup: every equation $a\\circ x=b$ and $y\\circ a=b$ has exactly one solution, so the multiplication table is a Latin square (each element appears once in every row and once in every column); loop: a quasigroup with an identity. Equational theory of a class of structures: the set of equations between terms that hold in all of them.",
 axioms: [
  "None beyond the equality axioms: $\\circ$ is merely required to be a function of two arguments, which the symbol declaration already says."
 ],
 theorems: [
  "No non-trivial equation is provable: two terms are provably equal from the magma axioms iff they are the same binary tree, so the free magma on $X$ is the set of binary trees with leaves labeled from $X$ and every magma is a quotient of a free one.",
  "The free magma on one generator has $C_{n-1}=\\frac1n\\binom{2n-2}{n-1}$ elements with $n$ leaves (the Catalan numbers $1,1,2,5,14,\\dots$), one for each way of bracketing $x\\circ x\\circ\\dots\\circ x$.",
  "Every magma has a universal associative quotient: the semigroup obtained by imposing $(a\\circ b)\\circ c=a\\circ(b\\circ c)$, through which every homomorphism into a semigroup factors.",
  "An identity, if it exists, is unique: $e=e\\circ e'=e'$.",
  "Counting: there are $n^{n^2}$ magmas on a labeled $n$-element set and $1,10,3330,178981952,\\dots$ up to isomorphism for $n=1,2,3,4$, against $1,5,24,188$ semigroups; almost all finite magmas have no structure at all."
 ],
 comments: [
  "The first box of the algebraic branch with an operation: one binary function symbol and no axiom, the specialization of [[fn]] to a single $S\\times S\\to S$. Every box of the branch above it is obtained by adding axioms or symbols, [[sg]] first (associativity).",
  "Natural magmas that are not semigroups: subtraction on $\\Z$ ($a-(b-c)\\ne(a-b)-c$), the average $\\frac{a+b}2$ on $\\Q$ (commutative and idempotent), exponentiation on the positive reals, the cross product on $\\R^3$, and the octonions ([[oo]]) under multiplication, the only non-associative structure higher up in the tree.",
  "The first-order theory is undecidable (the theory of semigroups, itself undecidable, can be encoded in it), but the equational theory is as trivial as a theory can be: no two distinct terms are equal.",
  "Quasigroups (every equation $a\\circ x=b$ and $y\\circ a=b$ uniquely solvable: Latin squares) and loops (quasigroups with identity) are the magmas with division; they lead toward groups by a different road than semigroups and monoids and are not drawn."
 ],
 modelcomments: [
  "Any multiplication table whatsoever is a magma, which is why the classification is hopeless and why the small examples chosen for the family tree are the ones with some redeeming feature: the free magma, the rock--paper--scissors magma, subtraction, the average, and the octonions."
 ],
 lean: {
  code: "class Mul (α : Type u) where\n  mul : α → α → α\n-- a magma is any type with [Mul α]; the free magma:\ninductive FreeMagma (α : Type u) : Type u\n  | of : α → FreeMagma α\n  | mul : FreeMagma α → FreeMagma α → FreeMagma α",
  notes: [
   "Mathlib has no class named `Magma`: a magma is simply a type with an instance of the notation class `Mul` (file `Mathlib/Algebra/Group/Defs.lean`; `Mul` itself is defined in Lean core), which supplies the symbol `*` and nothing else, exactly this entry's theory. The additive twin is `Add`. `Semigroup` is then `Mul` plus `mul_assoc`, so the arrow from this box to [[sg]] is literally `extends Mul`.",
   "The free magma is `FreeMagma α` (`Mathlib/Algebra/Free.lean`), an inductive type of binary trees, with its universal property `FreeMagma.lift` and the recursion principle `FreeMagma.recOnMul`; the universal associative quotient is `Magma.AssocQuotient` with `Magma.AssocQuotient.lift`, which is Mathlib's form of this entry's third key theorem. The uniqueness of an identity in a magma is not stated separately (it appears as `MulOneClass.ext`, uniqueness of the `MulOneClass` structure).",
   "The Catalan count is `catalan` with `catalan_eq_centralBinom_div` in `Mathlib/Combinatorics/Enumerative/Catalan.lean`, and the bijection with binary trees is `treesOfNumNodesEq`; the counts of finite magmas up to isomorphism are not in Mathlib."
  ],
  diff: "None in content: `[Mul α]` is this theory. The difference is one of status: Mathlib treats `Mul` as notation rather than as a structure worth naming, and never states theorems about magmas as such except through `FreeMagma` and `Magma.AssocQuotient`."
 }
},
sg: {
 featured: ["m:null2", "f:sg:free"],
 name: "Semigroups",
 summary: "A semigroup is a set with an associative binary operation; nothing else is assumed.",
 symbols: "Binary $\\circ$.",
 definitions: "Powers $a^n$ for $n\\ge1$; commutative; idempotent element ($a\\circ a=a$); subsemigroup; homomorphism. Free semigroup on $\\Sigma$: nonempty strings under concatenation.",
 axioms: [
  "$(a\\circ b)\\circ c=a\\circ(b\\circ c)$"
 ],
 theorems: [
  "Generalized associativity: every bracketing of $a_1\\circ\\dots\\circ a_n$ gives the same element, so brackets can be dropped.",
  "$a^m\\circ a^n=a^{m+n}$ and $(a^m)^n=a^{mn}$ for $m,n\\ge1$.",
  "Every finite semigroup contains an idempotent: some power of any element is idempotent.",
  "Every semigroup embeds in a monoid (adjoin an identity) and in the semigroup of maps of a set under composition."
 ],
 comments: [
  "The first algebraic structure in the tree and the weakest one worth naming: one operation, one axiom. Adding an identity gives [[mon]].",
  "The first-order theory of semigroups is undecidable, and so is the word problem for finitely presented semigroups (Markov 1947, Post 1947): the undecidability that runs through the algebraic column starts here."
 ],
 modelcomments: [
  "Every semigroup embeds in a monoid (adjoin an identity), but many natural examples have none: positive integers under $+$, nonempty strings, non-surjective transformations of a set, and the two-element null semigroup $x\\circ y=0$."
 ],
 lean: {
  code: "class Semigroup (G : Type u) extends Mul G where\n  mul_assoc : ∀ a b c : G, a * b * c = a * (b * c)",
  notes: [
   "File `Mathlib/Algebra/Group/Defs.lean`. The carrier is a type `G`; the class `Mul G` supplies the symbol `*`, and `Semigroup` adds the single axiom, exactly as in the tree. `CommSemigroup` adds `mul_comm`. The additive twin `AddSemigroup` (symbol `+`) is generated by the `to_additive` attribute, so each theorem is proved once for both notations.",
   "Generalized associativity is not a theorem but a tactic matter: `simp [mul_assoc]` or `ac_rfl` rebrackets any product. Powers `a ^ n` exist only once there is a `1` (they are the field `npow` of `Monoid`); for a bare semigroup one adjoins an identity with `WithOne G`, which is also mathlib's proof that every semigroup embeds in a monoid.",
   "Free semigroup: `FreeSemigroup α` (nonempty lists under append) with its universal property `FreeSemigroup.lift`. Instances: the positive naturals `ℕ+` under `+`, and every monoid, group and ring by the `extends` chain."
  ],
  diff: "None: the same single axiom on the same data. The one design difference is that Mathlib defines powers only once there is an identity, whereas this entry defines $a^n$ for $n\\ge1$ in a bare semigroup."
 }
},
rq: {
 featured: ["m:N", "f:rq:ninf"],
 name: "Robinson Arithmetic",
 summary: "Robinson arithmetic $Q$ is the theory of zero, successor, addition and multiplication given by seven axioms and no induction: finitely axiomatized, and already essentially undecidable.",
 symbols: "Constant $0$; unary ${}'$; binary $+$ and $\\cdot$.",
 definitions: "Numerals $1:=0'$, $2:=0''$, …; $a\\le b:=(\\exists c)\\bo{c+a=b}$.",
 axioms: [
  "$\\nt\\bo{a'=0}$",
  "$\\bo{a'=b'}\\imp\\bo{a=b}$",
  "$a\\ne0\\imp(\\exists b)\\bo{a=b'}$ (every nonzero number is a successor)",
  "$a+0=a$",
  "$a+b'=(a+b)'$",
  "$a\\cdot0=0$",
  "$a\\cdot b'=a\\cdot b+a$"
 ],
 theorems: [
  "Numeral arithmetic: for all naturals $m,n$, the numerals satisfy $\\underline m+\\underline n=\\underline{m+n}$, $\\underline m\\cdot\\underline n=\\underline{mn}$, and $\\underline m\\ne\\underline n$ when $m\\ne n$.",
  "$\\Sigma_1$-completeness: every true $\\Sigma_1$ sentence is provable in $Q$. A $\\Sigma_1$ sentence is a block of existential quantifiers in front of a formula whose remaining quantifiers are all bounded, $(\\forall x<t)$ or $(\\exists x<t)$; for example $(\\exists x)(\\exists y)\\bo{x\\cdot x+y\\cdot y=\\underline{25}}$. Existential assertions whose matrix contains unbounded quantifiers are not covered.",
  "Essential undecidability (Tarski, Mostowski, R. Robinson 1953): no consistent extension of $Q$ is decidable; hence Gödel's incompleteness for every consistent axiomatizable extension.",
  "Not provable in $Q$: $a+b=b+a$, $a\\cdot b=b\\cdot a$, $a\\ne a'$; these need induction."
 ],
 comments: [
  "Finitely axiomatized: seven sentences, no schema. Adding the induction schema gives [[nn]]; commutativity of $+$, for instance, is not provable without it.",
  "The third axiom stands in for induction just enough to make $\\le$ behave; without it not all recursive functions are representable.",
  "Gödel's theorem begins here: [[pa]] one step to the side is complete and decidable; the difference is multiplication."
 ],
 modelcomments: [
  "Models: $\\N$, and also $\\N\\cup\\{\\infty\\}$ with $\\infty'=\\infty$ and $\\infty+a=\\infty$, showing how little $Q$ fixes."
 ],
 lean: {
  code: "-- Not in Mathlib. Robinson arithmetic as an object theory would be a\n--   def FirstOrder.Language.arith : Language  with symbols 0, succ, +, *\n--   def Q : arith.Theory := {axiom₁, ..., axiom₇}\n-- Mathlib has instead the standard model and its properties:\ntheorem Nat.succ_ne_zero (n : ℕ) : n + 1 ≠ 0\ntheorem Nat.succ.inj {n m : ℕ} : n + 1 = m + 1 → n = m\ntheorem Nat.exists_eq_succ_of_ne_zero {n : ℕ} (h : n ≠ 0) : ∃ k, n = k + 1",
  notes: [
   "The commented lines of the snippet are a sketch of what a formalization would be, not checked declarations; only the three theorems are Mathlib names.",
   "Each of this entry's seven axioms is a theorem about `ℕ` in Lean's core (`Nat.succ_ne_zero`, `Nat.succ.inj`, `Nat.exists_eq_succ_of_ne_zero`, and the defining equations `Nat.add_zero`, `Nat.add_succ`, `Nat.mul_zero`, `Nat.mul_succ`, which hold by `rfl` since `+` and `*` are defined by recursion). What Mathlib lacks is the *theory* $Q$ as a set of sentences and the results about it (essential undecidability, the nonstandard models of this entry). `Mathlib/ModelTheory/Arithmetic`? does not exist; the closest is `FirstOrder.Language.ring` for the language of rings.",
   "The numeral facts this entry lists as key theorems are decided in Lean by `decide`, `norm_num` and `omega`, which is a decision procedure for linear arithmetic, i.e. for [[pa]]."
  ],
  diff: "Mathlib has the standard model and no theory; the atlas has the theory and lists the standard model among others. Lean's `ℕ` is an inductive type with induction built in, so the point of Robinson arithmetic, arithmetic *without* induction, cannot be expressed by dropping an axiom: one would have to build the object theory. Conversely every axiom here is definitional in Lean (`Nat.add` and `Nat.mul` are the recursions), which the atlas states as axioms because it has no recursion principle."
 }
},
pa: {
 featured: ["m:N", "f:pa:ns"],
 name: "Presburger Arithmetic",
 summary: "Presburger arithmetic is the first-order theory of zero, successor and addition with induction but without multiplication. It is complete and decidable.",
 symbols: "Constant $0$; unary ${}'$; binary $+$.",
 definitions: "Numerals; $a<b:=(\\exists c)\\bo{a+c'=b}$; congruence $a\\equiv b\\ (\\mathrm{mod}\\ n)$ for each numeral $n$ (needed for quantifier elimination).",
 axioms: [
  "$\\nt\\bo{a'=0}$",
  "$\\bo{a'=b'}\\imp\\bo{a=b}$",
  "$a+0=a$",
  "$a+b'=(a+b)'$",
  "$\\bo{A(0)\\land\\bo{(\\forall a)\\bo{A(a)\\imp A(a')}}}\\imp A(b)$ for every WFF $A$ of this language (induction)"
 ],
 theorems: [
  "$a+b=b+a$, $(a+b)+c=a+(b+c)$, and cancellation $a+c=b+c\\imp a=b$.",
  "Trichotomy: exactly one of $a<b$, $a=b$, $b<a$.",
  "$<$ is a discrete linear order with least element $0$.",
  "Quantifier elimination (Presburger 1929): every WFF is equivalent to a Boolean combination of $a<b$ and $a\\equiv b\\ (\\mathrm{mod}\\ n)$; hence completeness and decidability.",
  "Multiplication is not definable: $a\\cdot b$ would make the theory undecidable ([[nn]])."
 ],
 comments: [
  "Adding multiplication, its two recursion axioms, and induction for the WFFs of the enlarged language gives [[nn]] and destroys decidability: this single arrow is the sharpest picture of Gödel's theorem the tree offers.",
  "The decision procedure is expensive: doubly exponential lower bound (Fischer and Rabin 1974), triply exponential upper bound.",
  "Definable sets are exactly the eventually periodic ones (semilinear sets in several variables); multiplication is not definable, which is why the theory can be complete.",
  "Skolem arithmetic, $(\\N,\\cdot)$ without $+$, is also decidable: the other half of the same story."
 ],
 lean: {
  code: "-- Not in Mathlib as a theory. Its decision procedure is a tactic:\nexample (x y : ℕ) (h : 2 * x + 1 = 2 * y) : False := by omega\n-- The standard model with addition only is the type ℕ with its AddCommMonoid / LinearOrder instances.",
  notes: [
   "Presburger arithmetic is present in Mathlib as an *algorithm*: the `omega` tactic decides linear arithmetic over `ℕ` and `ℤ` with `+`, constants, `<`, `≤`, `=`, `∣` by numerals and integer division by numerals, which is the quantifier elimination of this entry's key theorems turned into a procedure (Lean's `omega` handles the quantifier-free universal fragment; full Presburger with alternating quantifiers is decidable but not implemented as a tactic). The `linarith` and `nlinarith` tactics do the same over ordered fields.",
   "The nonstandard models of this entry have no Lean form; `Nat` has exactly one model in Lean's type theory. Its first-order fragment, formulas in `+` only, is not isolated."
  ],
  diff: "Same as for Robinson arithmetic: theory versus standard model. In addition, what the atlas records as a theorem about the theory (decidability by quantifier elimination) is in Lean a tactic, i.e. a program with a soundness proof, and the object-level statement \"the theory of $(\\N,+)$ is decidable\" is not formalized."
 }
},
nn: {
 featured: ["m:N", "f:nn:ns"],
 name: "Peano Arithmetic",
 summary: "Peano arithmetic is the theory of zero, successor, addition and multiplication given by the Peano axioms: Robinson arithmetic plus induction, or Presburger arithmetic plus multiplication. Its standard model is the natural numbers $\\N$.",
 symbols: "None relative to Robinson arithmetic; the binary $\\cdot$ relative to Presburger arithmetic.",
 definitions: "$1:=0'$, $2:=0''$, …; $a\\le b:=(\\exists c)\\bo{a+c=b}$; $a<b:=a'\\le b$. Example: $P(n):=\\bo{n>1}\\land(\\forall a)(\\forall b)\\bo{\\bo{a>1}\\land\\bo{b>1}\\imp a\\cdot b\\ne n}$ says \"$n$ is prime\".",
 axioms: [
  "To Robinson arithmetic add induction: $\\bo{A(0)\\land\\bo{(\\forall a)\\bo{A(a)\\imp A(a')}}}\\imp A(b)$ for every WFF $A$.",
  "To Presburger arithmetic add $a\\cdot 0=0$ and $a\\cdot b'=a\\cdot b+a$, and extend the induction schema to every WFF of the enlarged language, including the WFFs that contain $\\cdot$ (induction for the old formulas alone would not suffice).",
  "Either way the result is the seven Peano axioms: $\\nt\\bo{a'=0}$; $\\bo{a'=b'}\\imp\\bo{a=b}$; $a+0=a$; $a+b'=(a+b)'$; $a\\cdot0=0$; $a\\cdot b'=a\\cdot b+a$; induction for every WFF $A$ of this language, $\\cdot$ included. (Robinson's third axiom becomes a theorem.)",
  "First order or second order: the first six axioms are first-order sentences either way; only the seventh, induction, has two readings. Read as above, as a _schema_ with one axiom for every WFF $A$ (so the list is infinite), it gives first-order Peano arithmetic, the theory of this box. Read as the single sentence $(\\forall S)\\bo{\\bo{0\\in S\\land(\\forall a)\\bo{a\\in S\\imp a'\\in S}}\\imp(\\forall b)\\bo{b\\in S}}$ with $S$ ranging over all subsets of the domain, it is Dedekind's second-order axiom, which cannot be written in this language and needs [[sets]]. The schema reaches only the definable subsets, which is why nonstandard models exist."
 ],
 theorems: [
  "Commutativity and associativity of $+$ and $\\cdot$; cancellation $a+c=b+c\\imp a=b$ and, for $c\\ne0$, $a\\cdot c=b\\cdot c\\imp a=b$; distributivity; $a\\cdot b=0\\imp\\bo{a=0\\lor b=0}$.",
  "Least number principle: every nonempty definable set has a least element (equivalent to induction); strong induction.",
  "Division with remainder: for every $a$ and every $b\\ne0$ there are unique $q$ and $r$ with $a=q\\cdot b+r$ and $r<b$.",
  "Euclid's algorithm and Bézout's identity in its natural-number form: for $a,b$ not both $0$ there are $x,y$ with $a\\cdot x=b\\cdot y+\\gcd(a,b)$ or $b\\cdot y=a\\cdot x+\\gcd(a,b)$ (the version with integer coefficients belongs to [[zz]]).",
  "Infinitely many primes (Euclid) and unique factorization into primes.",
  "Every primitive recursive function is representable, and the Chinese remainder theorem codes finite sequences ($\\beta$-function); these two facts drive Gödel's theorems."
 ],
 comments: [
  "Incomplete and essentially undecidable (Gödel 1931, Rosser 1936, Church 1936): some WFFs are neither provable nor refutable, and no consistent extension in this language is decidable.",
  "Consistent, provably so in [[sets]] (the standard model) and in primitive recursive arithmetic with induction up to $\\varepsilon_0$ (Gentzen 1936), but not provably within itself.",
  "Two further parents: the von Neumann construction inside [[sets]], where the axioms become theorems, and the specialization of [[sr]] to the initial semiring, $\\N$ being the unique semiring with exactly one homomorphism into every other.",
  "Kleene's axiom $a=b\\imp a'=b'$ is an instance of substitutivity and need not be listed."
 ],
 modelcomments: [
  "Not categorical: countable nonstandard models exist (Skolem 1934). Second-order induction (the seventh axiom with $S$ ranging over all subsets instead of the schema over WFFs) is categorical (Dedekind 1888) but needs [[sets]]."
 ],
 lean: {
  code: "inductive Nat where\n  | zero : Nat\n  | succ (n : Nat) : Nat\n-- the recursor Nat.rec is induction; addition and multiplication by recursion:\nprotected def Nat.add : Nat → Nat → Nat\n  | n, .zero => n\n  | n, .succ m => .succ (Nat.add n m)\n-- Peano's axioms are theorems: Nat.succ_ne_zero, Nat.succ.inj, Nat.rec (induction), Nat.add_zero, Nat.add_succ, ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted fields, bodies or proofs.",
   "The natural numbers are Lean's most basic inductive type, and this entry's seven axioms are its constructors, its recursor, and the defining equations of `+` and `*`. Induction is the eliminator `Nat.rec`, available for every predicate, in every universe, so it is second-order (indeed higher-order) induction: this is why Lean's `ℕ` is categorical and the nonstandard models of this entry do not appear. `Nat` also has kernel-accelerated arithmetic (GMP) so that numerals compute.",
   "The key theorems: commutativity etc. `Nat.add_comm`, `Nat.mul_comm`, `Nat.mul_eq_zero`; the least number principle `Nat.find` with `Nat.find_min`, strong induction `Nat.strong_induction_on`; division with remainder `Nat.div_add_mod`, `Nat.mod_lt`, Euclid `Nat.gcd_eq_gcd_ab` (Bézout), Euclid's lemma `Nat.Prime.dvd_mul`, infinitely many primes `Nat.exists_infinite_primes`, unique factorization `Nat.factorization` and `Nat.primeFactorsList_unique`; Gödel's β-function and representability of primitive recursive functions in `Mathlib/Computability/Primrec.lean` and `Partrec`, and the incompleteness theorems are not yet in Mathlib."
  ],
  diff: "Lean's `ℕ` is the standard model given by an inductive definition, not a first-order theory: induction ranges over all predicates rather than over formulas of a fixed language, so there is one model and Gödel's first theorem does not apply to it (it applies to Lean's own logic). The atlas's `Peano Arithmetic` box, a first-order theory with nonstandard models, has no Mathlib counterpart, while its canonical model is Lean's most fundamental type."
 }
},
dg: {
 featured: ["f:dg:tourn", "f:dg:lin"],
 name: "Digraphs",
 summary: "A directed graph, or digraph, is a set of vertices with a single binary relation $E$ (an arrow from $x$ to $y$ when $E(x,y)$) and no axioms at all: the theory of one binary relation, the first box of the relational branch above [[rel]], as the magmas are the first of the algebraic branch above [[fn]]. Graphs ($E$ symmetric), posets ($E$ reflexive, antisymmetric, transitive), preorders and equivalence relations are its specializations.",
 symbols: "Binary relation $E$ (read $E(x,y)$ as \"there is an arrow from $x$ to $y$\"); no operations.",
 definitions: "Loop: $E(x,x)$. Out-degree and in-degree of a vertex (number of arrows leaving it, arriving at it); source and sink (no incoming arrows; no outgoing arrows). Walk: a sequence of vertices each joined to the next by an arrow; path: a walk with no repeated vertex; cycle: a path returning to its start; Hamiltonian path or cycle: one visiting every vertex exactly once. Reachability $x\\to^*y$: a walk from $x$ to $y$ exists (the reflexive transitive closure of $E$, the least reflexive transitive relation containing it); strongly connected: every vertex reachable from every other. Directed acyclic graph (DAG): no cycle; topological ordering: a listing of the vertices in which every arrow points forward. Tournament: $E$ irreflexive, and exactly one of $E(x,y)$, $E(y,x)$ for $x\\ne y$ (the record of a round-robin competition). Hasse diagram of a poset: the digraph of its covering pairs. Subgraph (a subset of the vertices and arrows); isomorphism (a bijection between vertex sets preserving $E$ in both directions).",
 axioms: [
  "None beyond the equality axioms: $E$ is merely declared to be a binary relation."
 ],
 theorems: [
  "Reachability is the least reflexive transitive relation containing $E$ (its reflexive transitive closure); a relation is a preorder iff it equals its own reflexive transitive closure.",
  "Condensation: the strongly connected components of a finite digraph form a directed acyclic graph, and every finite DAG has a topological ordering, a linear order extending $E$.",
  "Every tournament has a Hamiltonian path (Rédei 1934), and a strongly connected tournament has a Hamiltonian cycle (Camion 1959).",
  "Counting: there are $2^{n^2}$ binary relations on $n$ labeled points and $2,10,104,3044,291\\,968,\\dots$ up to isomorphism (OEIS A000595, loops allowed); loopless digraphs number $2^{n(n-1)}$ labeled and $1,3,16,218,9608,1\\,540\\,944,\\dots$ up to isomorphism (A000273); tournaments $1,1,2,4,12,56,456,\\dots$ (A000568). Almost all digraphs have no symmetry at all.",
  "The first-order theory of one binary relation is undecidable (arithmetic can be encoded in it; Trakhtenbrot 1950 for the finite models), whereas its monadic second-order theory (quantifying also over sets of vertices) on trees is decidable (Rabin 1969)."
 ],
 comments: [
  "The root of the relational branch. A set with one binary relation and no axioms is the relational twin of a magma (one binary operation, no axioms): every theory of the relational branch is obtained from it by adding axioms: [[graph]] by symmetry and irreflexivity, [[pre]] by reflexivity and transitivity (after which $E$ is written $\\lesssim$), and from there [[eq]] by symmetry and [[po]] by antisymmetry. Tournaments are a special case not drawn.",
  "Digraphs are the generic finite structure: every finite relational structure can be encoded in one, and the isomorphism problem (deciding whether two given digraphs are the same up to renaming of vertices) for digraphs is equivalent to that for graphs (Babai 2015: solvable in quasi-polynomial time). Finite automata, Markov chains, dependency graphs and the Hasse diagrams of posets are digraphs with extra data.",
  "Variants that are not drawn: multigraphs (parallel arrows), hypergraphs (arrows of any arity), weighted or labeled digraphs (functions on the arrows, which leave the purely relational realm)."
 ],
 modelcomments: [
  "The models are the individual digraphs: tournaments, directed cycles and paths, the arrow relation of a finite automaton, every poset and every equivalence relation read as a relation, and every graph with each edge doubled into two arrows."
 ],
 lean: {
  code: "structure Digraph (V : Type u) where\n  Adj : V → V → Prop",
  notes: [
   "`Digraph V` (`Mathlib/Combinatorics/Digraph/Basic.lean`) is exactly this entry's theory: a binary relation `Adj` on the vertex type and nothing else, kept as a structure (data) rather than a class. Reachability is the reflexive transitive closure `Relation.ReflTransGen` of `Adj`, and `Relation.TransGen` is the transitive closure; the model-theoretic view of a relation as a structure for a language with one binary relation symbol is `FirstOrder.Language.graph` (`Mathlib/ModelTheory/Graph.lean`).",
   "Mathlib's digraph library is young: strongly connected components, condensation, topological sorting of DAGs and the theorems on tournaments are not there, while the undirected `SimpleGraph` library is extensive (see [[graph]]). Topological sorting is available indirectly for finite partial orders as a linear extension (`LinearExtension`)."
  ],
  diff: "None in content: `Digraph` is this theory. Mathlib treats a digraph as data on a fixed vertex type, where the atlas treats digraphs as the models of a theory."
 }
},
graph: {
 featured: ["m:pet", "m:k5", "f:graph:rand"],
 name: "Graphs",
 summary: "A graph is a digraph whose relation is symmetric and irreflexive: two vertices are joined by an edge or not, no vertex is joined to itself. The theory of one symmetric relation, where most of graph theory lives.",
 symbols: "None new; the relation $E$ of [[dg]] is now read as \"$x$ and $y$ are adjacent\".",
 definitions: "Degree of a vertex (number of neighbors); $k$-regular (every vertex has degree $k$; cubic: $3$-regular); leaf (degree $1$). Walk, path, cycle, Hamiltonian path and cycle as for [[dg]], along edges; girth: the length of the shortest cycle; connected: any two vertices joined by a path. Complete graph $K_n$ (all edges), cycle $C_n$, path $P_n$; tree (connected, no cycle); spanning tree (a tree inside the graph through all its vertices). Bipartite: the vertices split into two classes with edges only between the classes; $r$-partite: $r$ classes; complete bipartite $K_{m,n}$: all edges between a class of $m$ and a class of $n$ vertices. Planar: drawable in the plane without crossing edges; bridge: an edge whose removal disconnects the graph; subdivision: inserting new vertices in the middle of edges. Proper coloring: adjacent vertices get different colors; chromatic number $\\chi(G)$: the least number of colors needed; chromatic index: the same for edges sharing a vertex. Clique (pairwise adjacent vertices) and independent set (pairwise non-adjacent); subgraph and induced subgraph (a subset of the vertices with all the edges among them); automorphism (a renaming of the vertices preserving adjacency), automorphism group $\\mathrm{Aut}(G)$.",
 axioms: [
  "$E(x,y)\\imp E(y,x)$ (symmetry)",
  "$\\nt E(x,x)$ (no loops; a convention, dropped for graphs with loops)"
 ],
 theorems: [
  "Handshake lemma: in a finite graph the degrees add up to twice the number of edges, so the number of vertices of odd degree is even.",
  "Euler (1736): a connected finite graph has a closed walk using every edge exactly once iff every vertex has even degree.",
  "A finite graph with $n$ vertices is a tree iff it is connected and has exactly $n-1$ edges; every connected graph contains a spanning tree.",
  "Kuratowski (1930): a graph is planar iff it contains no subdivision of $K_5$ or of $K_{3,3}$.",
  "Four color theorem (Appel and Haken 1976; Robertson, Sanders, Seymour and Thomas 1997; Gonthier 2005 in Coq): every planar graph has a proper coloring with four colors; five colors are easy (Heawood 1890).",
  "Ramsey (1930): for every $k$ there is $R(k)$ such that every graph on $R(k)$ vertices contains a clique or an independent set of size $k$; $R(3)=6$, $R(4)=18$, and $R(5)$ is unknown.",
  "Turán (1941): a graph on $n$ vertices with no clique of size $r+1$ has at most as many edges as the complete $r$-partite graph with parts as equal as possible, with equality only for that graph.",
  "The random graph (Rado 1964): choosing each edge independently with probability $\\tfrac12$ on countably many vertices gives, almost surely, one graph up to isomorphism; its first-order theory is complete and decidable, while the first-order theory of all finite graphs is undecidable (Trakhtenbrot 1950).",
  "Counting: there are $2^{\\binom n2}$ graphs on $n$ labeled vertices and $1,2,4,11,34,156,1044,12\\,346$ up to isomorphism for $n\\le8$ (OEIS A000088); almost all graphs have no symmetry at all."
 ],
 comments: [
  "One of the two first specializations of [[dg]], the other being [[pre]]: symmetry versus order. The symmetric preorders are the equivalence relations ([[eq]]): graphs with a loop at every vertex that are disjoint unions of complete graphs. The two meet in the comparability graph of a poset (join $x$ and $y$ when they are comparable) and in its Hasse diagram (join $x$ and $y$ when one covers the other), and a graph together with a linear order of its vertices is the setting of Ramsey theory.",
  "Many theories of the tree carry a graph: the Cayley graph of a group (vertices the elements, an edge from $g$ to $gs$ for each generator $s$), the Hasse diagram of a poset, the zero-divisor graph of a ring (the nonzero elements $x,y$ with $xy=0$ joined), the $1$-skeleton of a triangulated manifold (its vertices and edges). The de Bruijn--Erdős theorem, that a graph is $k$-colorable iff all its finite subgraphs are, is the compactness theorem of [[lpc]] at work.",
  "Dropping the no-loops convention gives graphs with loops; allowing parallel edges gives multigraphs; allowing edges of any size gives hypergraphs; attaching numbers to edges gives weighted graphs. None is drawn."
 ],
 modelcomments: [
  "The models are the individual graphs: the empty graphs, complete graphs $K_n$, cycles, paths, trees, the Petersen graph (the standard counterexample), the random graph, and infinite ones such as the integer lattice $\\Z^2$ with nearest-neighbor adjacency. $K_5$ is tabulated by its adjacency relation."
 ],
 lean: {
  code: "structure SimpleGraph (V : Type u) where\n  Adj : V → V → Prop\n  symm : Symmetric Adj := by aesop_graph\n  loopless : Irreflexive Adj := by aesop_graph",
  notes: [
   "File `Mathlib/Combinatorics/SimpleGraph/Basic.lean`. `SimpleGraph V` is exactly this entry's theory: a binary relation `Adj` with symmetry and irreflexivity as fields, so a graph is a structure (data) rather than a class. Complete graphs, cycles, paths and the empty graph are `SimpleGraph.completeGraph`, `SimpleGraph.cycleGraph`, `SimpleGraph.pathGraph` and `⊥`; walks, paths, connectivity, degrees, colorings, cliques and trees are all developed (`SimpleGraph.Walk`, `SimpleGraph.Connected`, `SimpleGraph.degree`, `SimpleGraph.Colorable`, `SimpleGraph.chromaticNumber`, `SimpleGraph.IsClique`, `SimpleGraph.IsTree`).",
   "Key theorems present: the handshake lemma `SimpleGraph.sum_degrees_eq_twice_card_edges` with its corollary `SimpleGraph.even_card_odd_degree_vertices`; Euler's theorem as `SimpleGraph.Walk.IsEulerian.card_odd_degree`; trees as `SimpleGraph.isTree_iff_connected_and_card`; Turán's theorem as `SimpleGraph.isTuranMaximal_turanGraph`; Hall's marriage theorem `Finset.all_card_le_biUnion_card_iff_exists_injective`. Not in Mathlib: Kuratowski's theorem (planarity is not defined), the four color theorem (formalized in Coq, not in Lean), Ramsey numbers beyond the pigeonhole cases, and the Rado graph as a graph. Mathlib has the first-order language of graphs, `FirstOrder.Language.graph`, with the theory `FirstOrder.Language.Theory.simpleGraph` whose models are exactly the simple graphs (`Mathlib/ModelTheory/Graph.lean`): that is this entry's two axioms, stated in the logic of [[lpce]]."
  ],
  diff: "None in content: `SimpleGraph` has the two axioms of this entry and nothing else. Mathlib treats a graph as data on a fixed vertex type, where the atlas treats graphs as the models of a theory; `FirstOrder.Language.Theory.simpleGraph` connects the two views."
 }
},
po: {
 featured: [
  "f:po:pn",
  "f:po:div",
  "f:po:n"
 ],
 name: "Posets",
 summary: "A poset (partially ordered set) is a set with a binary relation $\\le$ that is reflexive, antisymmetric and transitive: the abstract form of \"is contained in\", \"divides\" and \"is at most\".",
 symbols: "The binary relation $\\le$, written infix.",
 definitions: "$a<b:=\\bo{a\\le b}\\land a\\ne b$; $a\\ge b:=b\\le a$. Comparable elements; chain (any two comparable; a total order, see [[tord]]); antichain (no two comparable). Least and greatest element, minimal and maximal element. Upper bound; least upper bound (join, $a\\lor b$) and greatest lower bound (meet, $a\\land b$) of two elements, when they exist. Monotone map ($a\\le b\\imp f(a)\\le f(b)$), order isomorphism, dual poset (reverse $\\le$), Hasse diagram, well-order (every nonempty subset has a least element).",
 axioms: [
  "$\\bo{a\\le b}\\land\\bo{b\\le a}\\imp a=b$ (antisymmetry: no ties; two elements each at most the other are the same element). Reflexivity and transitivity are inherited from [[pre]]."
 ],
 theorems: [
  "Least and greatest elements, joins and meets are unique when they exist (by antisymmetry).",
  "$<$ is irreflexive and transitive, and $\\le$ is recovered from it, so strict and weak orders are interdefinable.",
  "Every finite nonempty poset has minimal and maximal elements.",
  "A finite poset is determined by its covering relation, the Hasse diagram.",
  "Szpilrajn (1930): every partial order extends to a linear order.",
  "Dilworth (1950): a finite poset whose largest antichain has $w$ elements is a union of $w$ chains.",
  "Duality: reversing $\\le$ turns every theorem about posets into another (least $\\leftrightarrow$ greatest, meet $\\leftrightarrow$ join).",
  "Zorn's lemma, equivalent to Choice: if every chain has an upper bound, a maximal element exists.",
  "Well-founded induction: on a well-order, a property holding at $a$ whenever it holds below $a$ holds everywhere."
 ],
 comments: [
  "The central box of the relational branch, below [[pre]] and above [[tord]]: structure given by a relation rather than an operation. It meets the algebraic branch at [[sl]] and [[lat]], where $\\le$ becomes definable from an operation and conversely.",
  "A preorder ([[pre]]) drops antisymmetry; its quotient by $a\\sim b:\\equiv\\bo{a\\le b}\\land\\bo{b\\le a}$ is a poset. This is the situation of the model family trees: embeddability and quotient are preorders, not orders.",
  "A poset is a category with at most one arrow between two objects; monotone maps are functors and Galois connections are adjunctions.",
  "The first-order theory of posets is undecidable (posets interpret graphs); the theory of total orders ([[tord]]) is decidable (Läuchli and Leonard 1966)."
 ],
 modelcomments: [
  "Models: the chains $(\\N,\\le)$, $(\\Z,\\le)$, $(\\Q,\\le)$, $(\\R,\\le)$; $(\\mathcal P(X),\\subseteq)$; $(\\N^+,\\mid)$ divisibility; the subgroups of a group under inclusion; the ordinals under $\\in$; any set with equality as an antichain."
 ],
 lean: {
  code: "class Preorder (α : Type u) extends LE α, LT α where\n  le_refl : ∀ a : α, a ≤ a\n  le_trans : ∀ a b c : α, a ≤ b → b ≤ c → a ≤ c\n  lt := fun a b => a ≤ b ∧ ¬b ≤ a\n  lt_iff_le_not_le : ∀ a b : α, a < b ↔ a ≤ b ∧ ¬b ≤ a := by intros; rfl\nclass PartialOrder (α : Type u) extends Preorder α where\n  le_antisymm : ∀ a b : α, a ≤ b → b ≤ a → a = b\nclass LinearOrder (α : Type u) extends PartialOrder α, Min α, Max α, Ord α where\n  le_total : ∀ a b : α, a ≤ b ∨ b ≤ a\n  decidableLE : DecidableRel (· ≤ · : α → α → Prop) ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted fields, bodies or proofs.",
   "A poset is `PartialOrder α`, reached through `Preorder` (reflexive and transitive) by adding antisymmetry: Mathlib inserts the preorder step that this atlas mentions only in a comment. The strict order `<` is carried as data with the defining equation `lt_iff_le_not_ge`, the same data-with-default pattern as `npow` in monoids. `LinearOrder` adds totality together with decidability of `≤` and `min`, `max`, so that linear orders compute.",
   "Theorems: `le_antisymm_iff`, the duality `OrderDual α` (written `αᵒᵈ`, on which every theorem is reused with `≥`), Zorn `zorn_le`, Dilworth is not in Mathlib, Szpilrajn is `LinearExtension`/`extend_partialOrder` (`Mathlib/Order/Extension/Linear.lean`), well-founded induction `WellFounded.induction`, Hasse diagrams as the covering relation `⋖` (`CovBy`)."
  ],
  diff: "Mathlib's chain has one more link (`Preorder`) and one fewer primitive: `<` is defined from `≤` rather than interdefinable with it as a separate symbol. Its `LinearOrder` carries `DecidableRel` fields for `≤`, `<` and `=`, with `min`, `max` defined from them, a requirement with no classical counterpart; the fields may be filled classically (`Classical.decRel`), as they are for `ℝ`, so they do not promise an executable comparison. The atlas's `Posets` is otherwise identical to `PartialOrder`."
 }
},
pre: {
 featured: ["m:pre3", "f:pre:spec", "f:pre:reach"],
 name: "Preorders",
 summary: "A preorder (also called a quasi-order) is a set with a binary relation $\\lesssim$ that is reflexive and transitive: \"$a$ is at most as big as $b$\" without the promise that two elements each at most as big as the other are equal. It is a poset in which ties are allowed, and on a finite set it is the same thing as a topology.",
 symbols: "The binary relation $\\lesssim$ (the relation $E$ of [[dg]] under the two axioms below), written infix; $a\\gtrsim b:=b\\lesssim a$.",
 definitions: "Equivalent elements (a tie): $a\\sim b:=\\bo{a\\lesssim b}\\land\\bo{b\\lesssim a}$, an equivalence relation ([[eq]]). Strict part: $a<b:=\\bo{a\\lesssim b}\\land\\nt\\bo{b\\lesssim a}$. Down-set of $a$: $\\{x:x\\lesssim a\\}$; upward-closed set: one containing, with each element, everything above it. Monotone map: $a\\lesssim b\\imp f(a)\\lesssim f(b)$. Total preorder: any two elements comparable. Reflexive transitive closure of a relation $R$: the least preorder containing $R$ (reachability in the digraph of $R$). Specialization preorder of a topological space: $x\\lesssim y$ iff $x$ lies in the closure of $\\{y\\}$. Alexandrov topology of a preorder: the topology whose open sets are the upward-closed sets. Antisymmetrization: the poset of equivalence classes.",
 axioms: [
  "$a\\lesssim a$ (reflexivity)",
  "$\\bo{a\\lesssim b}\\land\\bo{b\\lesssim c}\\imp a\\lesssim c$ (transitivity)"
 ],
 theorems: [
  "The tie relation $a\\sim b$ is an equivalence relation, and $\\lesssim$ passes to its classes, where it is antisymmetric: every preorder is a poset of classes of mutually comparable elements (its antisymmetrization), and a preorder is a poset iff every class is a single element.",
  "Finite preorders are finite topological spaces: the upward-closed sets of a preorder form a topology whose specialization preorder is the preorder one started from, and on a finite set every topology arises in this way from exactly one preorder (Alexandrov 1937). Posets correspond to the $T_0$ spaces, equivalence relations to the spaces in which every open set is closed.",
  "The reflexive transitive closure of any relation $R$ is the least preorder containing $R$: $a\\lesssim b$ iff $b$ can be reached from $a$ along arrows of $R$. Every finite preorder is the reachability relation of itself read as a digraph.",
  "A preorder is the same thing as a category with at most one arrow between any two objects (a thin category); monotone maps are the functors between such categories, and the antisymmetrization is the skeleton.",
  "Counting: on $n$ labeled points there are $1,4,29,355,6942,209\\,527,\\dots$ preorders, equivalently topologies (OEIS A000798), and $1,3,9,33,139,718,4535,\\dots$ up to isomorphism (A001930); no closed formula is known for either.",
  "A preorder is total iff its antisymmetrization is a chain; the total preorders on $n$ labeled points are counted by the ordered Bell numbers $1,3,13,75,541,\\dots$ (A000670), one for each way of lining up the points with ties allowed."
 ],
 comments: [
  "The first station of the relational branch after [[dg]]: reflexivity and transitivity are what make a relation behave like \"at most\". Adding antisymmetry gives [[po]], adding symmetry instead gives [[eq]], so the two most used kinds of relation in mathematics, orders and equivalences, are the two children of this box.",
  "Preorders are the honest form of many comparisons that are not quite orders: divisibility on $\\Z$ ($a\\mid b$ and $b\\mid a$ whenever $a=\\pm b$), \"embeds into\" and \"is a quotient of\" between structures, growth of functions ($f\\lesssim g$ iff $f=O(g)$), implication between formulas, and the specialization relation of a topological space. In each case the tie $a\\sim b$ is a notion of \"same size\": associates, mutually embeddable, same growth rate, logically equivalent.",
  "The dictionary with topology is exact for finite sets and one-directional in general: every preorder gives an Alexandrov topology and every space gives a specialization preorder, and the two constructions are inverse to each other exactly on the spaces in which arbitrary intersections of open sets are open (the Alexandrov spaces)."
 ],
 modelcomments: [
  "Models: every poset and every equivalence relation; the specialization preorders of topological spaces (the Sierpinski space gives the chain $0<1$, the indiscrete two-point space gives two tied points); divisibility on $\\Z$; reachability in a digraph; embeddability of structures. On a given set the two extremes are equality (every class a single element, a poset) and the one-class preorder $a\\lesssim b$ for all $a,b$."
 ],
 lean: {
  code: "class Preorder (\u03b1 : Type u) extends LE \u03b1, LT \u03b1 where\n  le_refl : \u2200 a : \u03b1, a \u2264 a\n  le_trans : \u2200 a b c : \u03b1, a \u2264 b \u2192 b \u2264 c \u2192 a \u2264 c\n  lt := fun a b => a \u2264 b \u2227 \u00acb \u2264 a\n  lt_iff_le_not_ge : \u2200 a b : \u03b1, a < b \u2194 a \u2264 b \u2227 \u00acb \u2264 a := by intros; rfl\n\n/-- the tie relation and the quotient poset -/\ndef AntisymmRel (r : \u03b1 \u2192 \u03b1 \u2192 Prop) (a b : \u03b1) : Prop := r a b \u2227 r b a\ndef Antisymmetrization (\u03b1 : Type*) (r : \u03b1 \u2192 \u03b1 \u2192 Prop) [IsPreorder \u03b1 r] : Type _ :=\n  Quotient (AntisymmRel.setoid \u03b1 r)",
  notes: [
   "`Preorder \u03b1` is exactly this box: `\u2264` with reflexivity and transitivity, plus `<` carried as data with its defining equation (the same data-with-default pattern as `npow` in monoids). Mathlib writes the relation `\u2264` even without antisymmetry; this atlas writes `\u2272` to keep the two boxes apart.",
   "Theorems: the antisymmetrization `Antisymmetrization` built on `AntisymmRel.setoid` (the quotient by `a \u2264 b \u2227 b \u2264 a`, which is a `PartialOrder`), the specialization preorder `specializationPreorder` with `Specializes` (written `x \u2933 y`), Alexandrov spaces `AlexandrovDiscrete`, the reflexive transitive closure `Relation.ReflTransGen`, and preorders as thin categories `Preorder.smallCategory`."
  ],
  diff: "Identical to `Preorder \u03b1` except for the symbol: Mathlib reuses `\u2264` for preorders and makes `<` part of the structure. The Alexandrov correspondence between finite preorders and finite topologies is split in Mathlib between `AlexandrovDiscrete` and `specializationPreorder`, with no theorem stating the bijection for finite sets."
 }
},
eq: {
 featured: ["m:eq3", "f:eq:modn", "f:eq:ker"],
 name: "Equivalence Relations",
 summary: "An equivalence relation is a set with a binary relation $\\sim$ that is reflexive, symmetric and transitive: the abstract form of \"is the same as, for present purposes\". Its classes partition the set, and passing to the classes (the quotient) is how mathematics identifies things that differ only in irrelevant ways.",
 symbols: "The binary relation $\\sim$ (the relation $\\lesssim$ of [[pre]] under the symmetry axiom), written infix.",
 definitions: "Equivalence class of $a$: $[a]:=\\{x:x\\sim a\\}$. Quotient set $X/{\\sim}$: the set of classes; canonical map $x\\mapsto[x]$. Partition of $X$: a family of nonempty, pairwise disjoint subsets (the blocks) whose union is $X$. Kernel of a function $f$: $a\\sim b$ iff $f(a)=f(b)$. Finer and coarser: $\\sim_1$ is finer than $\\sim_2$ when $a\\sim_1 b$ implies $a\\sim_2 b$. Equivalence closure of a relation $R$: the least equivalence relation containing $R$. Congruence: an equivalence relation compatible with the operations of an algebraic structure, so that the quotient inherits them.",
 axioms: [
  "$a\\sim b\\imp b\\sim a$ (symmetry). Reflexivity $a\\sim a$ and transitivity $\\bo{a\\sim b}\\land\\bo{b\\sim c}\\imp a\\sim c$ are inherited from [[pre]], so an equivalence relation is a symmetric preorder."
 ],
 theorems: [
  "Equivalence relations on $X$ and partitions of $X$ are the same thing: the classes of an equivalence relation are nonempty, pairwise disjoint and cover $X$, and conversely \"lies in the same block\" is an equivalence relation; the two constructions are inverse to each other.",
  "Every function $f\\colon X\\to Y$ induces its kernel equivalence, and $X/{\\ker f}$ is in bijection with the image of $f$ by $[a]\\mapsto f(a)$; every equivalence relation is the kernel of its own canonical map $x\\mapsto[x]$. This is the first isomorphism theorem in its set-theoretic form.",
  "Universal property of the quotient: a function $g$ on $X$ that is constant on classes ($a\\sim b\\imp g(a)=g(b)$) factors uniquely through $X/{\\sim}$. This is how operations descend to quotients: to $\\Z/n$, to quotient groups, to Lindenbaum algebras.",
  "The equivalence relations on $X$ form a complete lattice under refinement, the partition lattice, with equality at the bottom and the one-class relation at the top; the equivalence closure of any relation $R$ exists (the reflexive transitive closure of $R\\cup R^{-1}$).",
  "Counting: on $n$ labeled points there are $B_n$ equivalence relations, the Bell numbers $1,1,2,5,15,52,203,877,4140,\\dots$ with $B_{n+1}=\\sum_k\\binom nk B_k$; up to isomorphism an equivalence relation is determined by the sizes of its classes, so there are $p(n)$ of them, the partitions of the integer $n$: $1,2,3,5,7,11,15,22,\\dots$",
  "$|X|=\\sum_C|C|$, the sum over the classes $C$: the class equation in its simplest form, which for a group acting on a set becomes the orbit decomposition and Burnside's counting lemma."
 ],
 comments: [
  "The other child of [[pre]], obtained by adding symmetry instead of antisymmetry. Read as a digraph, an equivalence relation is a disjoint union of complete digraphs with a loop at every vertex; it is not a specialization of [[graph]], whose relation is irreflexive by convention, although with loops allowed the equivalence relations would be exactly the graphs that are disjoint unions of complete graphs. A relation that is both antisymmetric and symmetric is equality, so the two children of [[pre]] overlap only in the discrete case.",
  "Quotients run through the whole tree: $\\Z$ is pairs of naturals modulo an equivalence ([[zz]]), $\\Q$ is pairs of integers modulo another ([[qq]]), $\\R$ is Cauchy sequences modulo \"the difference tends to zero\", $\\Z/n$ is congruence modulo $n$, the Lindenbaum algebra of [[pc]] is formulas modulo provable equivalence ([[ba]]), a theory in the sense of this website is a class of formal systems modulo two-way translation, and a mathematical structure is a presentation modulo generating the same functions. In algebra the relevant equivalences are the congruences, and the quotient inherits the operations.",
  "Equivalence relations are the symmetric preorders, so they inherit the dictionary with topology: a finite equivalence relation is a finite topological space in which every open set is closed, a disjoint union of indiscrete spaces."
 ],
 modelcomments: [
  "Models: equality (the finest relation on any set) and the one-class relation (the coarsest); congruence modulo $n$ on $\\Z$; \"same parity\", \"same cardinality\" on sets, isomorphism of structures, parallelism of lines; and every partition of a finite set, such as the tabulated $\\{1,2\\}\\mid\\{3\\}$."
 ],
 lean: {
  code: "/-- an equivalence relation bundled with its proof, so that quotients can be formed -/\nclass Setoid (\u03b1 : Sort u) where\n  r : \u03b1 \u2192 \u03b1 \u2192 Prop\n  iseqv : Equivalence r\n\nstructure Equivalence {\u03b1 : Sort u} (r : \u03b1 \u2192 \u03b1 \u2192 Prop) : Prop where\n  refl  : \u2200 x, r x x\n  symm  : \u2200 {x y}, r x y \u2192 r y x\n  trans : \u2200 {x y z}, r x y \u2192 r y z \u2192 r x z\n\ndef Quotient {\u03b1 : Sort u} (s : Setoid \u03b1) : Sort u := Quot s.r\n\n/-- the classes form a partition -/\ndef Setoid.IsPartition (c : Set (Set \u03b1)) : Prop :=\n  \u2205 \u2209 c \u2227 \u2200 a, \u2203! b \u2208 c, a \u2208 b",
  notes: [
   "Lean's core has the notion twice: `Equivalence r` is the three axioms as a proposition about a relation, and `Setoid \u03b1` bundles a relation with its proof so that `Quotient s` can be formed. Quotients are primitive in Lean's type theory (`Quot`), with `Quotient.mk`, `Quotient.sound` (equivalent elements have equal classes) and `Quotient.exact` (the converse) as the rules.",
   "Theorems: `Setoid.isPartition_classes` and `Setoid.mkClasses` (equivalence relations versus partitions), `Setoid.ker` and `Setoid.quotientKerEquivRange` (the first isomorphism theorem for sets), `Quotient.lift` (the universal property), `Setoid.completeLattice` (the partition lattice), `Relation.EqvGen` (equivalence closure), `Nat.bell` with `Nat.bell_succ` and `Nat.bell_eq_sum_partition` (Bell numbers), `Setoid.IsPartition.ncard_eq_finsum` (sizes of classes add up)."
  ],
  diff: "The atlas treats $\\sim$ as a relation symbol with three axioms; Lean's `Setoid` is the same data, but the quotient is a primitive type former rather than a set of classes, and the partition view is a separate predicate `Setoid.IsPartition` connected to it by theorems. Congruences of algebraic structures are `Con` and `AddCon` in Mathlib, built on `Setoid`."
 }
},
tord: {
 featured: ["m:chain3", "f:tord:r", "f:tord:n"],
 name: "Total Orders",
 summary: "A total order (also called a linear order or a chain) is a poset in which any two elements are comparable: $a\\le b$ or $b\\le a$. Its elements can be lined up in a row; the number lines $\\N$, $\\Z$, $\\Q$, $\\R$ are the standard examples.",
 symbols: "None new: the relation $\\le$ of [[po]] under the axiom below.",
 definitions: "$a<b:=\\bo{a\\le b}\\land a\\ne b$. $\\min(a,b)$, $\\max(a,b)$: the smaller and the larger of two elements, which always exist. Intervals $[a,b]$, $(a,b)$. Dense: between any two elements there is a third. Endpoints: a least and a greatest element, if present. Well-order: every nonempty subset has a least element. Order type: the isomorphism class of a total order; $\\omega$, $\\zeta$, $\\eta$, $\\lambda$ are the order types of $\\N$, $\\Z$, $\\Q$, $\\R$. Lexicographic (dictionary) order on pairs and on words; ordinal sum $A+B$: $A$ followed by $B$. Dedekind cut: a partition into a down-set and the rest. Order embedding: an injective map with $a\\le b$ iff $f(a)\\le f(b)$; order isomorphism: a bijective one.",
 axioms: [
  "$\\bo{a\\le b}\\lor\\bo{b\\le a}$ (totality, also called comparability or linearity)"
 ],
 theorems: [
  "Trichotomy: for any $a,b$ exactly one of $a<b$, $a=b$, $b<a$ holds. With $a\\land b=\\min(a,b)$ and $a\\lor b=\\max(a,b)$ every total order is a lattice, and a distributive one.",
  "Every finite total order with $n$ elements is isomorphic to $\\{1<2<\\dots<n\\}$: finite chains have no structure beyond their size, so there is exactly one for each $n$, and every finite nonempty chain has a least and a greatest element.",
  "Szpilrajn (1930): every partial order extends to a total order on the same set, and a partial order is the intersection of all its total extensions.",
  "Cantor (1895): any two countable dense total orders without endpoints are isomorphic, so $(\\Q,\\le)$ is the only one up to isomorphism, and every countable total order embeds in $\\Q$; the proof goes back and forth between the two orders, matching one element at a time.",
  "$(\\R,\\le)$ is, up to isomorphism, the only total order that is dense, without endpoints, Dedekind complete (every nonempty bounded set has a least upper bound) and separable (has a countable dense subset): Cantor's characterization of the real line by its order alone.",
  "Well-ordering theorem (Zermelo 1904, equivalent to the axiom of Choice): every set can be well-ordered. Well-orders are classified by the ordinals, each being isomorphic to exactly one ordinal, and they are the total orders on which transfinite induction and recursion work.",
  "The first-order theory of total orders is decidable (L\u00e4uchli and Leonard 1966), in contrast with the undecidable theories of posets and graphs; $(\\Q,<)$ and $(\\R,<)$ satisfy the same first-order sentences (both are dense without endpoints), while $(\\N,<)$ and $(\\Z,<)$ have their own decidable theories.",
  "Counting: one total order on $n$ unlabelled points and $n!$ on $n$ labeled points (the permutations). Countable total orders number $2^{\\aleph_0}$ up to isomorphism, and they are well-quasi-ordered under embedding (Laver 1971, proving Fra\u00efss\u00e9's conjecture)."
 ],
 comments: [
  "The child of [[po]] obtained by adding totality, and a second parent of [[of]]: an ordered field is a field whose underlying set carries a total order compatible with $+$ and $\\cdot$, so the number lines $\\Q$ and $\\R$ receive their order from this box and their arithmetic from [[fi]].",
  "Total orders are where order theory becomes one-dimensional: Hasse diagrams are vertical lines, every element other than an endpoint has a place between its neighbors, and order types replace shapes. The theory of order types (Cantor, Hausdorff) was the birthplace of set theory: the ordinals are the well-order types, and the first uncountable ordinal $\\omega_1$ and the continuum problem grew out of comparing them with $\\R$.",
  "Not every property of total orders is first-order: being well-ordered, being dense and complete, or having a given cardinality cannot be expressed by sentences about $\\le$ alone. This is why the ordinals and $\\R$ appear in the tree as models rather than as boxes, and why [[rr]] needs the second-order least-upper-bound axiom."
 ],
 modelcomments: [
  "Models: the finite chains $\\{1<\\dots<n\\}$, one per $n$; $(\\N,\\le)$, $(\\Z,\\le)$, $(\\Q,\\le)$, $(\\R,\\le)$; the ordinals; words under dictionary order; $\\N\\times\\N$ under lexicographic order (order type $\\omega^2$); any poset that happens to be a chain, such as the subgroups of $\\Z/p^k$ under inclusion."
 ],
 lean: {
  code: "class LinearOrder (\u03b1 : Type u) extends PartialOrder \u03b1, Min \u03b1, Max \u03b1, Ord \u03b1 where\n  le_total : \u2200 a b : \u03b1, a \u2264 b \u2228 b \u2264 a\n  decidableLE : DecidableRel (\u00b7 \u2264 \u00b7 : \u03b1 \u2192 \u03b1 \u2192 Prop)\n  decidableEq : DecidableEq \u03b1 := @decidableEqOfDecidableLE _ _ decidableLE\n  decidableLT : DecidableRel (\u00b7 < \u00b7 : \u03b1 \u2192 \u03b1 \u2192 Prop) := @decidableLTOfDecidableLE _ _ decidableLE\n  min := fun a b => if a \u2264 b then a else b\n  max := fun a b => if a \u2264 b then b else a\n  min_def : \u2200 a b, min a b = if a \u2264 b then a else b := by intros; rfl\n  max_def : \u2200 a b, max a b = if a \u2264 b then b else a := by intros; rfl\n  compare a b := compareOfLessAndEq a b\n  compare_eq_compareOfLessAndEq : \u2200 a b, compare a b = compareOfLessAndEq a b := by ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted fields, bodies or proofs.",
   "`LinearOrder \u03b1` adds totality `le_total` to `PartialOrder \u03b1`, together with decidability of `\u2264`, `=`, `<` and computable `min`, `max` and a three-way `compare`, so that total orders can compute (sorting, `Finset.max'`) when the instance is computable. The extra fields are definitional defaults, not extra assumptions in the classical sense, and they can be supplied noncomputably with `Classical.decRel`, as they are for `ℝ`: a `DecidableRel` field is a term of a type, not a promise that comparison of arbitrary represented values runs.",
   "Theorems: `lt_trichotomy`; `Finset.min'` and `Finset.max'` (finite chains have endpoints) and `Fintype.orderIsoFinOfCardEq` (a finite total order with $n$ elements is `Fin n`); Szpilrajn `extend_partialOrder`; Cantor's back-and-forth `Order.iso_of_countable_dense` and `Order.embedding_from_countable_to_dense`; the well-ordering theorem `WellOrderingRel` with `WellOrderingRel.isWellOrder`; well-orders as ordinals `Ordinal.type`."
  ],
  diff: "Same axiom; Mathlib's class carries decidability fields for the comparison (and `min`, `max`, `compare` built from them), a requirement without classical counterpart that is executable only when the instance is computable (it is not for `ℝ`), and well-orders are a separate mixin `IsWellOrder` on a relation. Cantor's characterization of $\\R$ by order alone is not in Mathlib, where the reals are constructed from Cauchy sequences and their order is a theorem about that construction."
 }
},
band: {
 featured: ["m:fb2", "m:rb22", "f:band:lz"],
 name: "Bands",
 summary: "A band is a semigroup in which every element is idempotent, $x\\circ x=x$. Semilattices are the commutative bands; left-zero and right-zero semigroups and their products, the rectangular bands, are the non-commutative building blocks.",
 symbols: "None.",
 definitions: "Rectangular band: a band with $x\\circ y\\circ x=x$; left-zero ($x\\circ y=x$) and right-zero ($x\\circ y=y$) bands; the natural preorder $x\\le y$ iff $x\\circ y\\circ x=x$, a partial order exactly when the band is commutative. Free band on $X$: words over $X$ modulo the consequences of $w\\circ w=w$; content of a word: the set of letters occurring in it. Congruence: an equivalence relation compatible with $\\circ$, so that the classes form a quotient band. Variety: the class of all semigroups satisfying a given set of equations (all bands, all semilattices, all rectangular bands are varieties).",
 axioms: [
  "$a\\circ a=a$"
 ],
 theorems: [
  "McLean's theorem (1954): every band is a semilattice of rectangular bands. The relation $x\\mathrel{\\mathcal J}y$ iff $x\\circ y\\circ x=x$ and $y\\circ x\\circ y=y$ is a congruence whose quotient is a semilattice and whose classes are rectangular bands.",
  "A rectangular band is isomorphic to a product $L\\times R$ of a left-zero and a right-zero band, with $(l,r)\\circ(l',r')=(l,r')$; so the rectangular bands with $n$ elements correspond to the factorizations $n=|L|\\cdot|R|$.",
  "The free band on $n$ generators is finite (Green and Rees 1952), with $1,6,159,332\\,380,\\dots$ elements; by contrast the free semigroup on one generator is already infinite. Two words are equal in the free band iff they have the same content and the same prefix and suffix data, recursively.",
  "The lattice of all varieties of bands is countably infinite and completely described (Biryukov, Fennemore, Gerhard 1970--71), one of the few lattices of varieties known in full; its bottom part is trivial $\\subset$ left-zero, right-zero, semilattices $\\subset$ rectangular, left and right normal, $\\dots$",
  "Every band is a regular semigroup ($x=x\\circ x\\circ x$), and a band is a semilattice iff it is commutative iff its natural preorder is antisymmetric."
 ],
 comments: [
  "Idempotence is a strong axiom: it kills all powers ($x^n=x$) and makes the free objects finite, for all bands and not only the commutative ones (the free band on $n$ generators has $1,6,159,332\\,380,\\dots$ elements, the free semilattice $2^n-1$), which is why bands, unlike semigroups, have a complete classification of their varieties and a decidable equational theory with explicit normal forms. Why the free bands are finite (the Green--Rees theorem above): idempotence $w\\circ w=w$ holds for every element $w$, not only for the generators. With $w=xy$ it gives $xyxy=(xy)(xy)=xy$, so $xyxyxy\\cdots$ with any number of repetitions is still $xy$; likewise $yxyxy=(yx)(yx)y=yxy$. Any word in which a block repeats shrinks, and over two letters every word collapses to one of $x,y,xy,yx,xyx,yxy$, the six elements of the tabulated free band. For $n$ letters the normal form of Green and Rees (the set of letters; the longest prefix that misses one letter, together with the letter completing the set; the mirror-image data for the suffix; recursively) leaves finitely many classes, which is where $1,6,159,332\\,380$ come from.",
  "Bands in the wild: the left-zero band of \"first wins\", the right-zero band of \"last wins\" (overwriting a memory cell), the flip-flop monoid (the right-zero band $\\{a,b\\}$ with an identity adjoined: the three instructions \"set\", \"reset\", \"do nothing\" of a one-bit memory), idempotent elements of a ring ($e^2=e$) when they commute, and the semilattices of $\\min$, $\\max$, $\\gcd$, $\\cap$ and $\\cup$.",
  "Up to isomorphism, bands number $1,3,10,46,251,\\dots$ for $n=1,\\dots,5$. Every singleton is a subband, so a band with at least two elements always splits into subbands; in this respect bands are the opposite of groups, which never split."
 ],
 modelcomments: [
  "The tabulated models are the free band on two generators (six elements) and the $2\\times2$ rectangular band; the left-zero semigroup, the flip-flop monoid and the two-element semilattices in the atlas are bands as well."
 ],
 lean: {
  code: "-- Not a class in Mathlib. A band is a semigroup with\n--   ∀ x : M, IsIdempotentElem x        (IsIdempotentElem x := x * x = x)\n-- or, for a bare operation,\n--   Std.IdempotentOp (· * ·)           (∀ x, x * x = x)\ndef IsIdempotentElem [Mul M] (p : M) : Prop := p * p = p",
  notes: [
   "Mathlib has no class `Band` and no theory of bands: idempotence is available as the predicate `IsIdempotentElem` on elements (`Mathlib/Algebra/Group/Idempotent.lean`, with `IsIdempotentElem.eq` unfolding it) and as `Std.IdempotentOp` on an operation, used by the `simp` and `ac` machinery. Semilattices are the exception: `SemilatticeInf`/`SemilatticeSup` are classes with idempotence (`inf_idem`) built in, so the commutative bands of this entry are in Mathlib under the order-theoretic name.",
   "McLean's theorem, rectangular bands, the finiteness of free bands and the lattice of varieties of bands are not formalized; a band would be set up as `[Semigroup M] (h : ∀ x : M, IsIdempotentElem x)` and the structure theory proved from scratch."
  ],
  diff: "The entry has a box that Mathlib does not have at all. Everything this entry says about bands beyond idempotence of elements is absent from Mathlib; the semilattice case is present under a different name and a different signature (lattice operations rather than one semigroup product)."
 }
},
sl: {
 featured: [
  "f:sl:px",
  "f:sl:gcd",
  "f:sl:and"
 ],
 name: "Semilattices",
 summary: "A semilattice is a commutative band, i.e., a commutative idempotent semigroup, equivalently a poset in which every two elements have a greatest lower bound; the two descriptions are linked by $a\\le b:\\equiv a\\land b=a$.",
 symbols: "From semigroups: none; the operation is now written $\\land$ and $\\le$ is defined. From posets: the binary operation $\\land$.",
 definitions: "From the operation: $a\\le b:=a\\land b=a$. From the order: $a\\land b:=$ the greatest lower bound of $a$ and $b$. Bounded semilattice: with a top element $1$ ($a\\land1=a$, an identity). Join-semilattice: the dual, with $\\lor$ and $a\\le b:\\equiv a\\lor b=b$. Meet of a finite set $\\bigwedge S$; ideal and filter; semilattice homomorphism.",
 axioms: [
  "From semigroups: $a\\land b=b\\land a$ and $a\\land a=a$.",
  "From posets: every two elements have a greatest lower bound, $(\\forall a)(\\forall b)(\\exists c)\\bo{c\\le a\\land c\\le b\\land(\\forall d)\\bo{\\bo{d\\le a\\land d\\le b}\\imp d\\le c}}$, and $a\\land b$ names it. The two routes give the same theory."
 ],
 theorems: [
  "The two definitions agree: $a\\le b:\\equiv a\\land b=a$ is a partial order in which $a\\land b$ is the meet, and the meet operation of a poset with binary meets is associative, commutative and idempotent; So the two parents describe the same structures, and every statement has an algebraic and an order-theoretic reading.",
  "$\\land$ is monotone in each argument.",
  "Every nonempty finite subset has a meet; $a\\land b\\le a$.",
  "The idempotent elements of any commutative monoid form a semilattice under the monoid operation.",
  "A commutative idempotent monoid is a bounded semilattice.",
  "The free semilattice on $X$ is the set of nonempty finite subsets of $X$ under union, so a semilattice generated by $n$ elements has at most $2^n-1$ elements.",
  "A finite meet-semilattice with a greatest element is a lattice: the join of $a,b$ is the meet of their common upper bounds."
 ],
 comments: [
  "Meet or join, $\\min$ or $\\max$. A semilattice has one operation, and whether it is called meet ($\\land$, greatest lower bound, with $a\\le b:\\equiv a\\land b=a$) or join ($\\lor$, least upper bound, with $a\\le b:\\equiv a\\lor b=b$) is a matter of convention: the two notions are dual, obtained from each other by reversing the order, and this entry takes the meet version as \"the\" semilattice. When the order is total (a chain, such as numbers under $\\le$), the greatest lower bound of two elements is just the smaller of the two, so $\\land$ is $\\min$ and $\\lor$ is $\\max$. In a general semilattice the order is only partial, so two elements need not have a smaller one: among the subsets of $\\{1,2,3\\}$ neither of $\\{1,2\\}$ and $\\{2,3\\}$ contains the other, yet their meet is $\\{2\\}$, the largest set below both; likewise $4\\land6=\\gcd(4,6)=2$ under divisibility. The meet is thus a minimum in a precise sense, but of a different set: $a\\land b$ is the greatest element among the common lower bounds of $a$ and $b$, not the smaller of $a$ and $b$, and the two agree exactly when $a$ and $b$ are comparable.",
  "The first box where the \"Combine\" and \"Compare\" branches meet: a semilattice is at once a semigroup and a poset, and each structure determines the other. The tree draws both parents; the definitions box says how each is obtained from the other.",
  "Meet- and join-semilattices are dual; calling the meet version \"the\" semilattice is a convention chosen so that $\\le$ reads \"below\".",
  "Semilattices form a variety, so free objects, quotients and products exist as for semigroups; the two-element semilattices $(\\{0,1\\},\\land)$ and $(\\{0,1\\},\\lor)$ already appear among the monoids."
 ],
 modelcomments: [
  "Models: $(\\{0,1\\},\\land)$; $(\\mathcal P(X),\\cap)$; $(\\N^+,\\gcd)$ and $(\\N^+,\\mathrm{lcm})$; $(\\N,\\min)$; the subspaces of a vector space under intersection; every chain with $a\\land b:=\\min(a,b)$."
 ],
 lean: {
  code: "class SemilatticeInf (α : Type u) extends Inf α, PartialOrder α where\n  inf_le_left : ∀ a b : α, a ⊓ b ≤ a\n  inf_le_right : ∀ a b : α, a ⊓ b ≤ b\n  le_inf : ∀ a b c : α, a ≤ b → a ≤ c → a ≤ b ⊓ c\n-- theorems: inf_comm, inf_assoc, inf_idem;  and the converse construction\ndef SemilatticeInf.mk' {α} [Inf α] (inf_comm : ∀ a b : α, a ⊓ b = b ⊓ a) (inf_assoc : ...) (inf_idem : ...) : SemilatticeInf α",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted fields, bodies or proofs.",
   "Mathlib takes the order route only: a meet-semilattice is a partial order with a binary operation `⊓` (data) satisfying the three inequalities that say it is the greatest lower bound. The algebraic route of this entry, a commutative idempotent semigroup, is the constructor `SemilatticeInf.mk'`, which defines `a ≤ b := a ⊓ b = a` and proves the three inequalities; the semigroup laws are the theorems `inf_comm`, `inf_assoc`, `inf_idem`. `SemilatticeSup` is the dual with `⊔`.",
   "Instances: `Prop` and `Set α` with `∧`/`∩`, `ℕ` with `min` (as a linear order every chain is a semilattice, `LinearOrder.toLattice`), `ℕ` with `gcd` through `GCDMonoid`, submodules and subgroups with intersection (`Submodule.instInfSet`), `Finset α` with `∩`."
  ],
  diff: "The atlas draws two parents (semigroups and posets) and proves them equivalent; Mathlib draws one (the order) and provides the other as a constructor. Mathlib's `⊓` is data with three inequality axioms, not a defined greatest lower bound, so \"the meet exists\" is built into the structure rather than being an axiom about the order. The entry's convention that meet is \"the\" semilattice matches Mathlib's default use of `⊓`."
 }
},
lat: {
 featured: [
  "f:lat:px",
  "f:lat:div",
  "f:lat:m3"
 ],
 name: "Lattices",
 summary: "A lattice is a set with two semilattice operations, meet $\\land$ and join $\\lor$, linked by absorption; equivalently a poset in which every two elements have both a greatest lower bound and a least upper bound.",
 symbols: "The binary operation $\\lor$.",
 definitions: "Bounded lattice: with least element $0$ and greatest $1$. Distributive: $a\\land(b\\lor c)=(a\\land b)\\lor(a\\land c)$. Modular: $a\\le c\\imp a\\lor(b\\land c)=(a\\lor b)\\land c$. Complement of $a$ in a bounded lattice: $b$ with $a\\land b=0$ and $a\\lor b=1$. Complete lattice: every subset has a meet and a join. Sublattice, lattice homomorphism (preserves both operations), ideal, filter. The pentagon $N_5$ and the diamond $M_3$: the two five-element lattices that are not distributive.",
 axioms: [
  "$\\lor$ is a semilattice operation: $(a\\lor b)\\lor c=a\\lor(b\\lor c)$ and $a\\lor b=b\\lor a$.",
  "Absorption: $a\\land(a\\lor b)=a$ and $a\\lor(a\\land b)=a$."
 ],
 theorems: [
  "The two orders agree: $a\\land b=a$ iff $a\\lor b=b$, so $\\lor$ is the join for the order defined by $\\land$.",
  "Idempotence of $\\lor$ (and of $\\land$) follows from absorption, which is why it is not an axiom.",
  "Dedekind, Birkhoff: a lattice is modular iff it has no sublattice $N_5$, and distributive iff it has neither $N_5$ nor $M_3$.",
  "Distributivity of $\\land$ over $\\lor$ implies that of $\\lor$ over $\\land$.",
  "In a distributive lattice complements are unique when they exist, and the complemented elements of a bounded distributive lattice form a Boolean algebra.",
  "Every finite lattice is complete and bounded.",
  "Knaster--Tarski: a monotone map of a complete lattice to itself has a least fixed point.",
  "Representation: every distributive lattice is isomorphic to a lattice of sets under $\\cap,\\cup$ (Birkhoff 1933, Stone 1936).",
  "Every lattice embeds in the lattice of partitions of some set (Whitman 1946)."
 ],
 comments: [
  "Two operations, one order. A lattice carries both a meet $\\land$ (greatest lower bound) and a join $\\lor$ (least upper bound) for the same order $a\\le b$, which can be read off from either: $a\\le b$ iff $a\\land b=a$ iff $a\\lor b=b$. The two operations are dual, so every theorem about lattices has a mirror image with $\\land$ and $\\lor$ exchanged and the order reversed. When the order is total, as for numbers, meet and join are simply $\\min$ and $\\max$ and every chain is a lattice. In general the order is partial, so two elements need not have a smaller or a larger one, and the meet and join are then third elements: the greatest common lower bound and the least common upper bound, as for subsets ($\\{1,2\\}\\land\\{2,3\\}=\\{2\\}$, $\\{1,2\\}\\lor\\{2,3\\}=\\{1,2,3\\}$) or for divisors ($\\gcd$ and $\\mathrm{lcm}$). \"Minimum\" and \"maximum\" are the right words only for comparable pairs; \"greatest lower bound\" and \"least upper bound\" always make sense, which is why the definitions use them.",
  "The definition can be read as equations (a variety, with free lattices, quotients and products as in the algebraic branch) or as an order (joins and meets); the two readings are interdefinable, which is what makes lattices the meeting point of the two branches.",
  "Lattices already present in the tree without a name: the subsets of a set (distributive and complemented: a Boolean algebra, [[ba]]); the open sets of a [[top]] space (a complete distributive lattice, a frame); the normal subgroups of a group (modular; the lattice of all subgroups need not be); the subspaces of a vector space (modular, not distributive); the ideals of a ring; the congruences of any algebra.",
  "The free lattice on three generators is infinite (Whitman 1941), though its word problem is decidable; the free distributive lattice on $n$ generators is finite: with $0$ and $1$ adjoined its size is the Dedekind number $2,3,6,20,168,7581,\\dots$ for $n=0,1,2,\\dots$, and without them $1,4,18,166,7579,\\dots$ for $n=1,\\dots,5$."
 ],
 modelcomments: [
  "Models: $(\\mathcal P(X),\\cap,\\cup)$; the divisors of $n$ under $\\gcd$ and $\\mathrm{lcm}$ (distributive); the five-element lattices $N_5$ and $M_3$; every chain; the subspaces of $\\R^n$; the partitions of a set under refinement."
 ],
 lean: {
  code: "class Lattice (α : Type u) extends SemilatticeSup α, SemilatticeInf α\nclass DistribLattice (α : Type u) extends Lattice α where\n  le_sup_inf : ∀ x y z : α, (x ⊔ y) ⊓ (x ⊔ z) ≤ x ⊔ y ⊓ z\nclass CompleteLattice (α : Type u) extends Lattice α, CompleteSemilatticeSup α, CompleteSemilatticeInf α, Top α, Bot α\n-- absorption is a theorem here:  sup_inf_self : a ⊔ a ⊓ b = a,  inf_sup_self : a ⊓ (a ⊔ b) = a",
  notes: [
   "A lattice is the union of the two semilattice structures on one partial order; the absorption laws of this entry are theorems (`sup_inf_self`, `inf_sup_self`), since both operations are already tied to the same `≤`. The purely equational presentation of this entry is available as the constructor `Lattice.mk'` from the two semigroup structures and absorption. `DistribLattice` adds one inequality (the other direction is automatic), modular lattices are the mixin `IsModularLattice`, complete lattices add arbitrary `⨆`, `⨅`, and `Order.Frame` is the class of the open sets of a topological space.",
   "Theorems: `Lattice.isModularLattice_iff_not_...`? The $N_5$ and $M_3$ characterizations are not in Mathlib; the Knaster–Tarski fixed point theorem is `OrderHom.lfp` with `OrderHom.map_lfp`; Birkhoff's representation for finite distributive lattices is `Mathlib/Order/Birkhoff.lean` (`LatticeHom.birkhoffSet`), and every distributive lattice's embedding into sets is `DistribLattice` + `Order.Ideal`/`PrimePair` results."
  ],
  diff: "Same content, opposite choice of primitives: the atlas adds `∨` with absorption to a meet-semilattice (an algebraic step), Mathlib glues two order-defined semilattices (an order step) and derives absorption. Mathlib's `Lattice` therefore has no axiom of its own, which the atlas cannot say, since its boxes are defined by what they add."
 }
},
dl: {
 featured: ["f:dl:div12", "f:dl:n5"],
 name: "Distributive Lattices",
 summary: "A distributive lattice is a lattice in which meet distributes over join, $a\\land(b\\lor c)=(a\\land b)\\lor(a\\land c)$, and hence join over meet. It is the common ancestor of Boolean algebras (add complements) and frames (add arbitrary joins with the distributive law for them), and the lattices of subsets, of divisors and of down-sets of a poset all have it; the pentagon and the diamond are exactly what it excludes.",
 symbols: "None new.",
 definitions: "Bounded distributive lattice ($0$ and $1$ present). Heyting algebra: a bounded distributive lattice with an implication $a\\imp b$, the largest $c$ with $c\\land a\\le b$ (every finite distributive lattice is one; the open sets of a space are one). Join-irreducible element: not $0$ and not a join of two smaller elements. Down-set of a poset: a subset closed downwards. Prime ideal, prime filter. Modular lattice: the weaker law $a\\le c\\imp a\\lor(b\\land c)=(a\\lor b)\\land c$, satisfied by the subspaces of a vector space and the normal subgroups of a group, which are not distributive in general.",
 axioms: [
  "$a\\land(b\\lor c)=(a\\land b)\\lor(a\\land c)$"
 ],
 theorems: [
  "Distributivity of $\\land$ over $\\lor$ implies that of $\\lor$ over $\\land$ (and conversely), so one law suffices; it also implies the modular law.",
  "Birkhoff, Dedekind: a lattice is distributive iff it contains neither the pentagon $N_5$ nor the diamond $M_3$ as a sublattice; modular iff it contains no $N_5$.",
  "Birkhoff's representation theorem: every finite distributive lattice is isomorphic to the lattice of down-sets of its poset of join-irreducible elements, so the finite distributive lattices and the finite posets correspond one to one; the counts are $1,1,1,2,3,5,8,15,26,47,\\dots$ for $n=1,\\dots,10$ elements (OEIS A006982).",
  "Stone, Priestley: every distributive lattice embeds in a lattice of sets (its prime ideals give the points), and the bounded distributive lattices are dual to the Priestley spaces, which specializes to Stone duality for Boolean algebras.",
  "In a distributive lattice complements are unique when they exist, and the complemented elements form a Boolean algebra; a bounded distributive lattice in which every element has a complement is a Boolean algebra.",
  "The free distributive lattice on $n$ generators (without $0$ and $1$) is finite, with $1,4,18,166,7579,\\dots$ elements for $n=1,\\dots,5$ (the Dedekind numbers minus two), against the free lattice on three generators, which is infinite."
 ],
 comments: [
  "One parent, [[lat]], one axiom. Two children by two different additions: [[ba]] adds the complements $\\nt$ with $0,1$, [[fr]] adds arbitrary joins and the distributive law for them. Before this box existed the arrow from [[lat]] to [[ba]] added distributivity and complements together, and [[fr]] descended from [[lat]] directly; Mathlib's hierarchy (lattice, distributive lattice, then Boolean and Heyting algebras) is the one drawn now.",
  "Where the law holds: subsets of a set, divisors of a number under $\\gcd$ and $\\mathrm{lcm}$, down-sets of a poset, chains, open sets of a space. Where it fails: the subspaces of a vector space of dimension $\\ge2$ (three lines through the origin in the plane form $M_3$) and the normal subgroups of a group, which form a modular lattice that is in general not distributive (the lattice of all subgroups need not even be modular); the lattice of all topologies on a set, which is not even modular.",
  "Heyting algebras, the models of intuitionistic propositional logic, sit between this box and [[ba]]: they are distributive lattices with an implication, Boolean when $a\\lor\\nt a=1$, and the frames of [[fr]] are the complete ones."
 ],
 modelcomments: [
  "Models: the power set of a set, the divisors of $12$ (distributive, not Boolean: $2$ has no complement), the three-element chain, the down-sets of any poset, the open sets of $\\R$. Non-models: $M_3$ (three atoms under a top) and $N_5$ (the pentagon), the subspace lattice of $\\R^2$."
 ],
 lean: {
  code: "class DistribLattice (α : Type*) extends Lattice α where\n  le_sup_inf : ∀ x y z : α, (x ⊔ y) ⊓ (x ⊔ z) ≤ x ⊔ y ⊓ z\n\ntheorem exists_birkhoff_representation (α : Type u) [Finite α] [DistribLattice α] :\n    ∃ (β : Type u) (_ : DecidableEq β) (_ : Fintype β) (f : LatticeHom α (Finset β)), Injective f",
  notes: [
   "`DistribLattice` states one distributive inequality (`le_sup_inf`); the equalities `inf_sup_left` and `sup_inf_left` follow, and `DistribLattice.ofInfSupLe` builds the class from the other law. Birkhoff's representation is `exists_birkhoff_representation` (an injective lattice homomorphism into finite sets), with `OrderIso.lowerSetSupIrred` as the isomorphism with the down-sets of the join-irreducibles (`SupIrred`); `HeytingAlgebra` extends the class, and `BooleanAlgebra.toDistribLattice` and `Order.Frame.toDistribLattice` are the two children's instances.",
   "The $N_5$ and $M_3$ characterization and the counts of finite distributive lattices are not in Mathlib."
  ],
  diff: "Same definition; Mathlib takes an inequality as the axiom and derives both distributive laws, as this entry's first theorem says."
 }
},
fr: {
 featured: ["m:fr5", "f:fr:ropen", "f:fr:topos"],
 name: "Frames",
 summary: "A frame is a complete lattice in which finite meets distribute over arbitrary joins: $a\\land\\bigvee S=\\bigvee\\{a\\land s:s\\in S\\}$. The open sets of any topological space form one, with intersection and union, and a frame is the algebraic shadow of a space seen through its open sets alone: this box is where the relational branch (lattices) meets the continuum branch (topology).",
 symbols: "Arbitrary joins $\\bigvee S$ and meets $\\bigwedge S$ for every subset $S$, extending the binary $\\lor$ and $\\land$ of [[lat]]; least and greatest elements $0=\\bigvee\\varnothing$, $1=\\bigwedge\\varnothing$.",
 definitions: "Complete lattice: a lattice in which every subset has a join and a meet (either suffices: the meet of $S$ is the join of its lower bounds). Heyting algebra: a bounded lattice with an implication $a\\imp b$ characterized by $c\\le a\\imp b$ iff $c\\land a\\le b$; pseudo-complement $\\nt a:=a\\imp0$, the largest element disjoint from $a$. Every frame is a Heyting algebra, with $a\\imp b=\\bigvee\\{c:c\\land a\\le b\\}$. Point of a frame: a frame homomorphism to the two-element frame $\\{0,1\\}$ (for the frame of open sets of a space, each point $x$ gives one, $U\\mapsto[x\\in U]$). Spatial frame: one isomorphic to the frame of open sets of some space, equivalently one with enough points to separate elements. Locale: a frame regarded as a space, with the arrows reversed. Frame homomorphism: preserves finite meets and arbitrary joins (the inverse image of a continuous map does exactly this).",
 axioms: [
  "Completeness: every subset $S$ has a least upper bound $\\bigvee S$ (second-order: it quantifies over subsets)",
  "$a\\land\\bigvee S=\\bigvee\\{a\\land s:s\\in S\\}$ for every $a$ and every subset $S$ (finite meets distribute over arbitrary joins)"
 ],
 theorems: [
  "The open sets of a topological space form a frame under $\\cap$ and $\\bigcup$, and the inverse image of a continuous map is a frame homomorphism in the other direction; so frames with reversed arrows (locales) are a pointless version of topology, and the construction arrow from [[top]] is this passage from points to open sets.",
  "Every frame is a Heyting algebra, hence distributive, and the implication is $a\\imp b=\\bigvee\\{c:c\\land a\\le b\\}$; in the frame of open sets, $U\\imp V$ is the interior of $(X\\setminus U)\\cup V$ and $\\nt U$ the interior of the complement.",
  "A finite lattice is a frame iff it is distributive (arbitrary joins are finite joins), so the finite frames are exactly the finite distributive lattices, $1,1,1,2,3,5,8,15,26,\\dots$ up to isomorphism for $n=1,\\dots,9$ elements (OEIS A006982), each the lattice of down-sets of a finite poset (Birkhoff).",
  "Not every frame is spatial, and not every space is recovered from its frame: a space is determined by its open sets iff it is sober (every irreducible closed set is the closure of exactly one point); the sober spaces and the spatial frames correspond to each other exactly (the adjunction between spaces and locales restricts to an equivalence there). Every Hausdorff space is sober; a space with two points that cannot be told apart by open sets is not.",
  "Frames and Boolean algebras are different strengthenings of distributive lattices, and neither contains the other: a Boolean algebra need not be complete (the finite or cofinite subsets of $\\N$), and a frame need not have complements (the open sets of $\\R$, where the complement of an open interval is not open). Both at once is a complete Boolean algebra, such as a power set.",
  "The topologies on a fixed set, ordered by inclusion, form a complete lattice (the meet is the intersection, the join the topology generated by the union), which for sets with at least three points is not distributive and so not a frame; it is a lattice of frames rather than a frame."
 ],
 comments: [
  "Two parents in different branches: [[dl]] supplies the order structure (distributivity, and now arbitrary joins with the distributive law for them), [[top]] supplies the examples and the point of the exercise, the open sets of a space as an algebraic object. The construction arrow from [[top]] does not add axioms on the same carrier: it replaces the points by the open sets as the objects studied, and is of the same kind as the arrows that build $\\Z$ from $\\N$.",
  "Compared with [[ba]], its neighbor: Boolean algebras emphasize complements and finite operations (the propositional calculus), frames emphasize arbitrary unions and the implication of intuitionistic logic (a Heyting algebra is to intuitionistic logic what a Boolean algebra is to classical logic, and the open sets of a space are the standard model of intuitionistic logic).",
  "Complete lattices and Heyting algebras are kept as definitions inside this box rather than as boxes of their own; they would be worth separating if other branches came to depend on them (complete lattices in fixed-point theory and domain theory, Heyting algebras in logic).",
  "Pointless topology (Johnstone, \"Stone spaces\", 1982) develops topology from frames alone; several theorems, such as Tychonoff's, then hold without the axiom of Choice."
 ],
 modelcomments: [
  "Models: the open sets of any space; in particular the power set of any set (the discrete topology), the chain $\\{0<1\\}$ (open sets of a point), the three-element chain (open sets of the Sierpiński space), the down-sets of any poset (Alexandrov topology), the open sets of $\\R$; every finite distributive lattice; every complete Boolean algebra. Not models: incomplete Boolean algebras, non-distributive complete lattices such as $M_3$, $N_5$ and the lattice of all topologies on a three-point set."
 ],
 lean: {
  code: "class Order.Frame (α : Type*) extends CompleteLattice α, HeytingAlgebra α where\n  inf_sSup_le_iSup_inf (a : α) (s : Set α) : a ⊓ sSup s ≤ ⨆ b ∈ s, a ⊓ b\n\n/-- the open sets of a space, and their frame structure -/\nstructure TopologicalSpace.Opens (α : Type*) [TopologicalSpace α] where\n  carrier : Set α\n  is_open' : IsOpen carrier\ninstance : Order.Frame (TopologicalSpace.Opens α) := Order.Frame.ofMinimalAxioms ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted fields, bodies or proofs.",
   "`Order.Frame α` is exactly this box: a complete lattice with the distributive law `inf_sSup_le_iSup_inf` (the other inequality is automatic), packaged with the Heyting implication it induces; `Order.Frame.ofMinimalAxioms` builds a frame from the two axioms of the entry. `Order.Coframe` is the dual, and a `CompleteDistribLattice` is both.",
   "The open sets of a space are the type `TopologicalSpace.Opens α` with its instance `TopologicalSpace.Opens.instFrame`, and `TopologicalSpace.Opens.comap` is the frame homomorphism induced by a continuous map. Sober spaces are `QuasiSober` (plus `T0Space`); `Locale` is Mathlib's name for the opposite category of frames. The lattice of all topologies on a type is `TopologicalSpace.instCompleteLattice`."
  ],
  diff: "Same definition. Mathlib bundles the Heyting implication into the class and proves the frame law for `Opens` from the minimal axioms; the correspondence between sober spaces and spatial frames is only partly formalized (`QuasiSober` on the space side, no spatiality predicate on the frame side)."
 }
},
ba: {
 featured: [
  "m:bool2",
  "f:ba:pn",
  "f:ba:freen"
 ],
 name: "Boolean Algebras",
 summary: "A Boolean algebra is a bounded distributive lattice in which every element has a complement. The well-formed formulas of the propositional calculus modulo provable equivalence form the free Boolean algebra on the variables, and every Boolean algebra is a quotient of a free one (formulas modulo provable equivalence in some propositional theory). It is the structure that \"and\", \"or\", \"not\" share with the subsets of a set.",
 symbols: "From distributive lattices: the constants $0,1$ and the unary operation $\\nt$ (complement). From the propositional calculus: none; the carrier is built.",
 definitions: "$a\\imp b:=\\nt a\\lor b$; symmetric difference $a\\oplus b:=(a\\land\\nt b)\\lor(\\nt a\\land b)$, under which a Boolean algebra is a ring with $a\\cdot a=a$ (a Boolean ring). Atom: a minimal nonzero element; atomic, atomless, complete algebras. Ultrafilter; Stone space (the set of ultrafilters). Lindenbaum algebra of the propositional calculus: WFFs modulo $S\\Leftrightarrow T$ provable, with $\\nt$, $\\lor$ acting on classes.",
 axioms: [
  "From distributive lattices, bounds: $a\\land0=0$ and $a\\lor1=1$; complements: $a\\land\\nt a=0$ and $a\\lor\\nt a=1$ (distributivity is inherited from [[dl]]).",
  "From the propositional calculus: none; the Lindenbaum construction produces a structure satisfying the lattice axioms and these."
 ],
 theorems: [
  "Complements are unique; $\\nt\\nt a=a$; De Morgan, $\\nt(a\\land b)=\\nt a\\lor\\nt b$.",
  "The axioms are self-dual under exchanging $\\land,\\lor$ and $0,1$, so every theorem has a dual.",
  "Huntington (1904): commutativity, distributivity, identities and complements alone axiomatize Boolean algebras.",
  "A single equation in the Sheffer stroke also suffices, and, together with associativity and commutativity of $\\lor$, the Robbins equation suffices (McCune 1996, by automated proof).",
  "Boolean algebras and Boolean rings are the same structures: $a\\oplus b$ and $a\\land b$ give a ring with $a\\oplus a=0$ (characteristic $2$ except for the one-element algebra $0=1$), and $a\\lor b=a\\oplus b\\oplus ab$ recovers the join; Ideals are kernels.",
  "The quotient by a maximal ideal is $\\mathbb B_2$.",
  "Stone (1936): every Boolean algebra is isomorphic to the algebra of clopen subsets of its Stone space, a compact totally disconnected space; hence every Boolean algebra is a subalgebra of some $\\mathcal P(X)$, and the finite ones are exactly $\\mathcal P(\\{1,\\dots,n\\})$, of size $2^n$.",
  "The Lindenbaum algebra of $n$ propositional variables is the free Boolean algebra on $n$ generators, with $2^{2^n}$ elements.",
  "A WFF is a theorem iff its class is $1$.",
  "The theory of Boolean algebras is decidable (Tarski 1949)."
 ],
 comments: [
  "This box closes a loop in the tree: the propositional calculus is a formal system; its Lindenbaum algebra satisfies the lattice axioms; and the two-element algebra is the model in which the theorems are exactly the WFFs sent to $1$. Logic, algebra and order say the same thing here, which is why the box has a parent in two branches.",
  "Relation to [[pc]]: every Boolean algebra can serve as an algebra of truth values for the propositional calculus (a valuation into any Boolean algebra sends each theorem to $1$), and the two-element algebra $\\mathbb B_2$ already decides theoremhood, which is why truth tables work. This is a relation between two theories, not between a theory and one structure: the calculus is _algebraized_ by the variety of Boolean algebras (Blok and Pigozzi). The one structure that is literally the standard model of [[pc]] is $\\mathbb B_2$, and the WFFs modulo provable equivalence form another Boolean algebra, the free one. The two theories are distinct, which is why both are boxes: this theory is not even complete (\"there is an atom\" holds in $\\mathbb B_2$ and fails in the countable atomless algebra), so, like the theory of groups, it has many non-isomorphic models.",
  "Relatives: Heyting algebras (take implication $\\imp$ as primitive with $c\\le a\\imp b$ iff $c\\land a\\le b$, define $\\nt a:=a\\imp0$, and drop $a\\lor\\nt a=1$; the models of intuitionistic logic; the open sets of a topological space form one, see [[fr]]), orthomodular lattices (drop distributivity; the closed subspaces of a Hilbert space, quantum logic), cylindric algebras (add quantifiers; first-order logic)."
 ],
 modelcomments: [
  "Models: $\\mathbb B_2=\\{0,1\\}$; $\\mathcal P(X)$ for any set $X$; the finite and cofinite subsets of $\\N$; $\\mathcal P(\\N)$ modulo finite sets; the regular open subsets of $\\R$; the clopen subsets of the Cantor set (the free algebra on countably many generators); the Lindenbaum algebra of any propositional theory."
 ],
 lean: {
  code: "class BooleanAlgebra (α : Type u) extends DistribLattice α, HasCompl α, SDiff α, HImp α, Top α, Bot α where\n  inf_compl_le_bot : ∀ x : α, x ⊓ xᶜ ≤ ⊥\n  top_le_sup_compl : ∀ x : α, ⊤ ≤ x ⊔ xᶜ\n  le_top : ∀ a : α, a ≤ ⊤\n  bot_le : ∀ a : α, ⊥ ≤ a\n  sdiff_eq : ∀ x y : α, x \\ y = x ⊓ yᶜ := by aesop\n  himp_eq : ∀ x y : α, x ⇨ y = y ⊔ xᶜ := by aesop\n-- Boolean rings and the equivalence:  BooleanRing α,  BooleanRing.toBooleanAlgebra,  BooleanAlgebra.toBooleanRing",
  notes: [
   "A Boolean algebra is a distributive lattice with complement, set difference `\\\\` and implication `⇨` as data (defaulted by equations), bounds, and the two complement inequalities; this entry's `a ∧ ¬a = 0` and `a ∨ ¬a = 1` are the theorems `inf_compl_eq_bot`, `sup_compl_eq_top`. `HeytingAlgebra` is the intuitionistic weakening (implication primitive, complement `xᶜ := x ⇨ ⊥`), `GeneralizedBooleanAlgebra` drops the top. The Boolean ring correspondence is the pair of instances `BooleanRing.toBooleanAlgebra`, `BooleanAlgebra.toBooleanRing` (`Mathlib/Algebra/Ring/BooleanRing.lean`).",
   "Stone's representation theorem is not fully in Mathlib (the Stone space of a Boolean algebra exists as the spectrum of the Boolean ring, `PrimeSpectrum`, and `Profinite`/`Stonean` categories exist); Huntington's and Robbins's axiomatizations are not; instances: `Bool`, `Prop`, `Set α`, `Finset α` (when `α` is finite), `Filter` lattices for the co-Heyting side, and the regular open sets."
  ],
  diff: "Mathlib's Boolean algebras come from the order side only: the entry's second parent, the Lindenbaum construction on the propositional calculus, has no counterpart, since Mathlib never builds the algebra of formulas modulo provability. Mathlib also carries three operations the entry defines (`\\\\`, `⇨`, and complement as primitive rather than derived from `0`, `1` and distributivity); as always, this is data-with-defaults for computation."
 }
},
fset: {
 featured: [
  "f:fset:vw",
  "f:fset:ns"
 ],
 name: "Finite Sets",
 summary: "Finite set theory is ZF without the axiom of Infinity: first-order logic with $\\in$ and the axioms of extensionality, union, power set, replacement and foundation. Its standard model is the hereditarily finite sets. Dropping Infinity does not assert that every set is finite (every model of ZF is still a model), so this is the common base to which [[sets]] adds Infinity; the theory that is equivalent to Peano arithmetic is the stronger one obtained by adding the negation of Infinity together with the existence of transitive closures (Kaye and Wong 2007), whose only well-founded model is the hereditarily finite sets.",
 symbols: "The binary predicate $\\in$. Nothing else is primitive.",
 definitions: "$x\\subseteq y:=(\\forall z)\\bo{z\\in x\\imp z\\in y}$; $\\varnothing$; $\\{x,y\\}$, $\\{x\\}$; $\\bigcup x$, $x\\cup y$, $x\\cap y$; $\\mathcal P(x)$; Kuratowski pair $( x,y):=\\{\\{x\\},\\{x,y\\}\\}$; product $x\\times y$; relations, equivalence relations and quotients $x/{\\sim}$, functions, bijections; von Neumann naturals $0:=\\varnothing$, $n':=n\\cup\\{n\\}$, each of which is a set; \"$x$ is finite\": $x$ is in bijection with some von Neumann natural; \"$x$ is infinite\".",
 axioms: [
  "Extensionality: $(\\forall z)\\bo{z\\in x\\Leftrightarrow z\\in y}\\imp x=y$",
  "Union: $(\\exists u)(\\forall z)\\bo{z\\in u\\Leftrightarrow(\\exists w)\\bo{w\\in x\\land z\\in w}}$",
  "Power set: $(\\exists p)(\\forall z)\\bo{z\\in p\\Leftrightarrow z\\subseteq x}$",
  "Replacement (schema): if $(\\forall u\\in x)(\\exists!\\,v)A(u,v)$ then $(\\exists r)(\\forall v)\\bo{v\\in r\\Leftrightarrow(\\exists u\\in x)A(u,v)}$",
  "Foundation: $x\\ne\\varnothing\\imp(\\exists y\\in x)(\\forall z\\in x)\\nt\\bo{z\\in y}$"
 ],
 theorems: [
  "Separation, $(\\exists s)(\\forall z)\\bo{z\\in s\\Leftrightarrow\\bo{z\\in x\\land A(z)}}$, and Pairing, $(\\exists p)(\\forall z)\\bo{z\\in p\\Leftrightarrow\\bo{z=x\\lor z=y}}$, follow from Replacement and Power set.",
  "$\\varnothing$ exists (some set exists, since the domain of first-order logic is nonempty) and is unique.",
  "$( a,b)=( c,d)\\imp\\bo{a=c\\land b=d}$; there is no set of all sets (Russell).",
  "Induction on $\\in$ (from Foundation) proves properties of all sets.",
  "The theory obtained by adding the negation of Infinity and the existence of transitive closures is bi-interpretable with Peano arithmetic (Ackermann 1937, Kaye and Wong 2007): code $\\{a_1,\\dots,a_k\\}$ as $2^{a_1}+\\dots+2^{a_k}$; conversely the von Neumann naturals with $+$ and $\\cdot$ defined by recursion satisfy the Peano axioms, and the two translations are inverse to each other. So those two theories have the same consistency strength and Gödel's theorems apply to both; the weaker theory of this box, with Infinity merely omitted, interprets Peano arithmetic but is not equivalent to it.",
  "Neither the existence of an infinite set nor its non-existence is provable: $V_\\omega$ satisfies the axioms together with \"every set is finite\", and $V$ satisfies them together with Infinity.",
  "Choice for finite families of sets is provable by induction.",
  "The general axiom of Choice is not needed at this level."
 ],
 comments: [
  "Why this box exists. The algebraic branch ([[sg]] through [[fi]], [[gr]], [[modu]]) and the vector spaces above it never quantifies over subsets: \"a group is a set with an operation\" uses the word _set_ only for the universe of discourse, which [[lpce]] supplies. So those boxes need no set theory at all, and they do not descend from this one. Set theory enters where an axiom mentions sets of elements: the open sets of [[top]], the $\\sigma$-algebra of [[mea]], the least upper bound axiom of [[rr]]. This box separates the part of set theory that is finite combinatorics from the one axiom, Infinity, that [[sets]] adds.",
  "Finite set theory with the negation of Infinity (and transitive closures) and Peano arithmetic are two notations for the same mathematics, the hereditarily finite sets; the choice between numbers and sets as primitives is one of taste, and the tree records both with a comment rather than an arrow, since neither extends the other.",
  "Every nonstandard model of Peano arithmetic yields, by the Ackermann coding, a model of finite set theory containing sets that the model believes finite but are not."
 ],
 modelcomments: [
  "Models: the hereditarily finite sets $V_\\omega$, the unique well-founded model in which every set is finite; every model of ZF; the Ackermann model built on any model of Peano arithmetic."
 ],
 lean: {
  code: "-- Finite sets of elements of a type, as a multiset without duplicates:\nstructure Finset (α : Type u) where\n  val : Multiset α\n  nodup : Multiset.Nodup val\n-- Hereditarily finite sets as an object of set theory: ZFSet with the predicate  IsHereditarilyFinite? (not in Mathlib)\n-- Finiteness of a set or type:  Set.Finite s,  Finite α,  Fintype α",
  notes: [
   "The snippet is a sketch, not a checked declaration: the question mark marks a name that does not exist in Mathlib.",
   "Mathlib has no theory \"ZF minus Infinity\"; finiteness is a property (`Set.Finite`, `Finite α`) or a computable structure (`Fintype α` with an enumeration, `Finset α`), and induction on finite sets is `Finset.induction_on`, the counterpart of this entry's induction on `∈`. The hereditarily finite sets $V_\\omega$ could be carved out of `ZFSet` (the sets of finite rank, `ZFSet.rank`) but this has not been done.",
   "The bi-interpretation with arithmetic is present in a different guise: `Finset ℕ` and `ℕ` are related by binary expansion (`Nat.bitIndices`, `Nat.sum_map_two_pow_bitIndices`), and `Encodable`/`Denumerable` instances give the codings of hereditarily finite objects by numbers."
  ],
  diff: "The atlas makes this a theory whose models are the hereditarily finite sets and their nonstandard cousins; Mathlib has only the standard model, spread over several types (`Finset`, `Fintype`, `Set.Finite`), and no axiom system. Because Lean's foundation already contains an infinite type (`ℕ`), the question this entry isolates, where infinity enters, is answered at the root in Lean rather than one axiom above."
 }
},
sets: {
 featured: [
  "f:sets:v",
  "f:sets:l"
 ],
 name: "Sets",
 summary: "Set theory (ZF) is finite set theory plus the axiom of Infinity, which asserts one set containing $0$ and closed under successor. It is the ambient theory in which every infinite structure of the tree (the reals, function spaces, manifolds) is built; the axiom of choice is added one box further up.",
 symbols: "None new.",
 definitions: "$\\omega$: the least inductive set, whose elements are the von Neumann naturals. Ordinals (transitive sets well-ordered by $\\in$), successor and limit ordinals; cardinals, $\\aleph_0=|\\omega|$, $2^{\\aleph_0}=|\\mathcal P(\\omega)|$; equinumerosity, countable and uncountable; transfinite recursion; the cumulative hierarchy $V_0=\\varnothing$, $V_{\\alpha+1}=\\mathcal P(V_\\alpha)$, $V_\\lambda=\\bigcup_{\\alpha<\\lambda}V_\\alpha$.",
 axioms: [
  "Infinity: $(\\exists I)\\bo{\\varnothing\\in I\\land(\\forall z)\\bo{z\\in I\\imp z\\cup\\{z\\}\\in I}}$.",
  "Choice is not assumed here; it is the one axiom that [[zfc]] adds."
 ],
 theorems: [
  "$\\omega$ exists and is the least inductive set; it satisfies the Peano axioms with $n':=n\\cup\\{n\\}$, and is the set that finite set theory cannot form.",
  "Cantor: no surjection $x\\to\\mathcal P(x)$, so there are uncountable sets and no largest cardinal.",
  "Schröder--Bernstein: injections both ways give a bijection.",
  "Recursion theorem: a function on $\\omega$ may be defined by $f(0)$ and $f(n')$ in terms of $f(n)$.",
  "Transfinite recursion on the ordinals.",
  "Every set lies in some $V_\\alpha$ (by Foundation).",
  "Without Choice: every set has a transitive closure and a rank.",
  "Countable choice is not provable, so \"every infinite set contains a copy of $\\omega$\" and the countability of countable unions of countable sets already need a fragment of [[zfc]].",
  "Löwenheim--Skolem: if ZF has a model it has a countable one.",
  "Gödel and Cohen: the continuum hypothesis and Choice are independent of ZF."
 ],
 comments: [
  "Which boxes need this one. Boxes whose axioms quantify only over elements ([[sg]] through [[fi]], [[gr]], [[la]], and the number systems as constructions on the domain) are first-order theories over [[lpce]] and do not descend from here: \"a group is a set with an operation\" uses _set_ only for the universe of discourse. Set theory is required when an axiom quantifies over subsets or functions: the open sets $\\tau$ of [[top]], the $\\sigma$-algebra $\\Sigma$ of [[mea]], the least upper bound axiom of [[rr]] (\"every bounded subset\"), a basis of an infinite-dimensional [[vs]]. Those boxes have Sets among their parents, or are second-order theories; what never mentions an infinite set needs at most [[fset]].",
  "Consistency is unprovable inside ZF (Gödel II) and no inconsistency is known; ZF is not finitely axiomatizable (Montague 1961).",
  "Pairs, equivalence classes and Dedekind cuts are sets, so this box is an ancestor of [[zz]], [[qq]], [[rr]] and everything built from them; the constructions use Infinity only from $\\R$ onward ($\\Z$ and $\\Q$ live in finite set theory element by element, but as completed sets they need $\\omega$).",
  "Choice reappears higher up: bases of vector spaces ([[vs]]), Tychonoff's theorem ([[top]]), non-measurable sets ([[mea]]), wild automorphisms of $\\C$ ([[cc]]); those theorems need [[zfc]], not this box."
 ],
 modelcomments: [
  "If ZF has a model it has a countable one (Löwenheim--Skolem), so the axioms do not pin down \"the\" universe of sets; the same non-categoricity as for [[nn]]."
 ],
 lean: {
  code: "-- A model of ZFC built inside type theory (Mathlib/SetTheory/ZFC/Basic.lean):\ninductive PSet : Type (u + 1)\n  | mk (α : Type u) (A : α → PSet) : PSet          -- pre-sets: a type of indices and a family\ndef ZFSet : Type (u + 1) := Quotient PSet.setoid    -- pre-sets modulo extensional equivalence\ninstance : Membership ZFSet ZFSet := ...\ntheorem ZFSet.ext {x y : ZFSet} : (∀ z, z ∈ x ↔ z ∈ y) → x = y\n-- and the axioms as theorems: ZFSet.pair, ZFSet.sUnion, ZFSet.powerset, ZFSet.omega, ZFSet.sep, ZFSet.image, ZFSet.regularity, ZFSet.choice",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted fields, bodies or proofs.",
   "Set theory is not Mathlib's foundation; it is a *construction* inside type theory: `PSet` is Aczel's encoding (a set is a family of sets indexed by a type), `ZFSet` its quotient by extensional equality, and each ZFC axiom of this entry is a theorem about `ZFSet` (`ZFSet.omega` is Infinity; `ZFSet.choice` uses Lean's `Classical.choice`). Ordinals and cardinals are separate types `Ordinal`, `Cardinal` with their own arithmetic and `Cardinal.mk` measuring any type. The everyday \"sets\" of Mathlib are `Set α := α → Prop`, subsets of a type, with `⋃`, `⋂`, `𝒫`, and no membership between sets of different types.",
   "Consequences available: Cantor `Cardinal.cantor`, Schröder–Bernstein `Function.Embedding.antisymm`, Zorn `zorn_le` and the well-ordering theorem `exists_wellOrder`, transfinite recursion `WellFounded.fix` and `Ordinal.limitRecOn`, the cumulative hierarchy `ZFSet.rank`; the independence results (Gödel's $L$, forcing) are not in Mathlib."
  ],
  diff: "The biggest difference of the whole comparison. In the atlas, `Sets` is the ambient theory from which the infinite structures are built; in Lean the ambient theory is the Calculus of Inductive Constructions with universes, `Sets` is one constructed type among many, and the entry's parent arrow (add Infinity to finite set theory) becomes a construction arrow from type theory. The universe hierarchy `Type u` plays the role of Grothendieck universes, which is stronger than ZFC (it proves the consistency of ZFC)."
 }
},

zfc: {
 featured: [
  "f:zfc:l",
  "f:zfc:v"
 ],
 name: "Sets with Choice",
 summary: "Set theory with the axiom of choice (ZFC): ZF plus the one axiom that every family of nonempty sets has a choice function. It is the theory in which most of mathematics is written, and the axiom is the source of every well-ordering, every basis and every maximal ideal that cannot be written down.",
 symbols: "None new.",
 definitions: "Choice function on a family $\\mathcal F$ of nonempty sets: $f$ with $f(x)\\in x$ for all $x\\in\\mathcal F$. Well-ordering of a set; cardinal of any set as the least ordinal in bijection with it; $|x|\\le|y|$ and cardinal comparability; Zorn's lemma (a poset in which every chain has an upper bound has a maximal element); ultrafilter; the weaker forms: countable choice ($\\mathcal F$ countable), dependent choice, choice for finite families (a theorem of ZF).",
 axioms: [
  "Choice: $(\\forall\\mathcal F)\\bo{\\varnothing\\notin\\mathcal F\\imp(\\exists f)(\\forall x\\in\\mathcal F)\\bo{f(x)\\in x}}$"
 ],
 theorems: [
  "Equivalents over ZF: the well-ordering theorem (Zermelo 1904), Zorn's lemma, cardinal comparability ($|x|\\le|y|$ or $|y|\\le|x|$), Tychonoff's theorem, and \"every vector space has a basis\" (Blass 1984).",
  "Consequences that ZF alone does not give: every field has an algebraic closure and every nonzero ring a maximal ideal.",
  "Every infinite set has a countable subset.",
  "Countable unions of countable sets are countable.",
  "Ultrafilters exist, and the compactness theorem for first-order logic of arbitrary size follows.",
  "Pathologies: a non-measurable subset of $\\R$ (Vitali), the Banach--Tarski paradox, a well-ordering of $\\R$ that no explicit construction exhibits (ZFC does not exclude a definable one: in $L$ the well-ordering is definable); in Solovay's model of ZF plus dependent choice every set of reals is measurable, so these need Choice.",
  "Independence: $L\\models\\mathrm{ZFC}$, so Choice is consistent with ZF if ZF is (Gödel 1938).",
  "Forcing gives models of ZF in which Choice fails (Cohen 1963): not the forcing extension itself, which satisfies Choice when the ground model does, but a symmetric submodel of it.",
  "The continuum hypothesis is independent of ZFC in the same way.",
  "Choice for finite families and for families with a definable selector is provable in ZF.",
  "The axiom is needed exactly when no uniform rule picks the elements."
 ],
 comments: [
  "The box exists so that \"uses the axiom of choice\" is visible as one arrow: the algebraic branch never needs it for its axioms, [[sets]] never needs it for $\\omega$, ordinals or the reals, and the theorems higher in the tree that depend on it (bases of infinite-dimensional [[vs]], Tychonoff in [[top]], non-measurable sets in [[mea]], Hahn--Banach in [[bs]], wild automorphisms in [[cc]]) can now point here.",
  "The choice axiom asserts the existence of a simultaneous selection function without supplying any selection rule, which is why some mathematicians decline it and why Lean makes it an explicit axiom (\"Classical.choice\") rather than a theorem. It is not the first non-constructive principle of the tree: constructive mathematics already objects to excluded middle in [[pc]] and predicativists to the power set in [[fset]]; and definability, computability and constructivity are three different demands (a definable object need not be computable, and ZF without Choice already proves the existence of objects that no algorithm produces).",
  "Global choice (a single class function choosing from every nonempty set) is a stronger form used in class theories; the axiom of determinacy is an alternative incompatible with Choice under which all sets of reals are measurable."
 ],
 modelcomments: [
  "Models: the constructible universe $L$ (Choice is a theorem there, with a definable well-ordering), the von Neumann universe $V$ under the intended interpretation, $V_\\kappa$ for inaccessible $\\kappa$; non-models: Solovay's model and the Feferman--Lévy model of ZF."
 ],
 lean: {
  code: "-- Lean's choice is an axiom of the logic, stronger than ZFC's: it chooses from every nonempty *type*.\naxiom Classical.choice {α : Sort u} : Nonempty α → α\nnoncomputable def Classical.choose {p : α → Prop} (h : ∃ x, p x) : α\ntheorem Classical.em (p : Prop) : p ∨ ¬p              -- excluded middle, derived from choice (Diaconescu)\n-- inside the constructed model of set theory:\ntheorem ZFSet.choice_mem (x : ZFSet) (h : ∅ ∉ x) : ∃ f, ∀ y ∈ x, f y ∈ y? -- (ZFSet.choice, Mathlib/SetTheory/ZFC/Basic.lean)\ntheorem zorn_le, exists_wellOrder, Cardinal.le_total ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted statements, and the question mark marks a signature not verified against Mathlib.",
   "Choice in Lean is not an axiom of set theory but of the ambient logic: `Classical.choice` produces an element of any nonempty type, and `Classical.choose` extracts a witness from any existence proof. It is one of Lean's three axioms (with propositional extensionality and quotient soundness), it is marked so that `#print axioms` reveals every theorem that depends on it, and definitions using it are `noncomputable`. Excluded middle is derived from it, so classical logic and choice enter together.",
   "The ZFC form of this entry is the theorem `ZFSet.choice` about the constructed model, proved from `Classical.choice`. The equivalents and consequences of this entry are present: `zorn_le`, `exists_wellOrder`, `Cardinal.linearOrder` (comparability is the totality of the order on cardinals), `Module.Basis.ofVectorSpace`, `isCompact_pi_infinite` (Tychonoff), `Ultrafilter.exists_le`, a Vitali set, which Mathlib does not construct; Banach–Tarski is not in Mathlib."
  ],
  diff: "Lean's choice is global choice on types, strictly stronger than the set-theoretic axiom and unavoidable in Mathlib (nearly every analysis theorem depends on it), whereas this entry isolates Choice as one optional axiom above `Sets`. The independence results (Gödel's `L`, Cohen's forcing, Solovay's model) have no Lean counterpart yet. Choice in the ambient logic does not force it on the structures studied: just as ZFC proves the existence of models of ZF in which choice fails, a Lean development could construct a model of this entry's `Sets` whose internal choice principle fails; what is absent is the formalization, not the possibility."
 }
},
mon: {
 featured: ["f:mon:sig", "f:mon:nat"],
 name: "Monoids",
 summary: "A monoid is a semigroup with an identity element.",
 symbols: "Constant $e$.",
 definitions: "$a^0:=e$. Invertible element: $(\\exists b)\\bo{a\\circ b=e\\land b\\circ a=e}$. Free monoid on $\\Sigma$: all strings under concatenation, with the empty string as $e$.",
 axioms: [
  "$e\\circ a=a\\ \\land\\ a\\circ e=a$"
 ],
 theorems: [
  "The identity is unique: if $e'$ is also an identity then $e'=e'\\circ e=e$.",
  "An inverse, when it exists, is unique, and $(a\\circ b)^{-1}=b^{-1}\\circ a^{-1}$.",
  "The invertible elements form a group, the unit group.",
  "$a^m\\circ a^n=a^{m+n}$ for $m,n\\ge0$.",
  "A monoid homomorphism must send $e$ to $e$ (this does not follow from preserving $\\circ$).",
  "Cayley for monoids: every monoid embeds in the monoid of all maps of a set under composition, by $a\\mapsto(x\\mapsto a\\circ x)$."
 ],
 comments: [
  "The identity is unique, and so is the inverse of any invertible element.",
  "The equational theory is decidable: two terms are provably equal from the monoid axioms alone iff they become the same string after removing brackets and $e$, which is the normal form in the free monoid. This concerns consequences of the axioms only; a particular monoid may satisfy further equations (with $a\\circ a=e$ one has $a^4=a^2$ although $a^3\\ne a^2$), and for finitely presented monoids the word problem, deciding equality from given extra relations, is undecidable (Markov 1947, Post 1947), as is the first-order theory.",
  "Add inverses to get [[gr]]; add commutativity to get [[cmon]], and from there a second operation to get [[sr]]."
 ],
 modelcomments: [
  "Models: $(\\N,+,0)$, $(\\N,\\cdot,1)$, strings under concatenation, all maps $X\\to X$ under composition, every group."
 ],
 lean: {
  code: "class MulOneClass (M : Type u) extends One M, Mul M where\n  one_mul : ∀ a : M, 1 * a = a\n  mul_one : ∀ a : M, a * 1 = a\n\nclass Monoid (M : Type u) extends Semigroup M, MulOneClass M where\n  npow : ℕ → M → M := npowRec\n  npow_zero : ∀ x, npow 0 x = 1\n  npow_succ : ∀ (n : ℕ) (x), npow (n + 1) x = npow n x * x",
  notes: [
   "The two-sided identity, both halves as in the atlas, lives in `MulOneClass`; `Monoid` joins it to `Semigroup` by `extends`, which is how the tree's arrows appear in Lean. The power operation is carried as data with its two defining equations, so that an instance (matrices, say) can supply a faster `npow`; the default `npowRec` is filled in otherwise.",
   "Units and inverses: `Units M` (notation `Mˣ`) is the group of invertible elements, `IsUnit a` the predicate; uniqueness of inverses is `inv_eq_of_mul_eq_one_left` and friends. Homomorphisms are `MonoidHom` (`M →* N`), which by definition send `1` to `1` (`map_one`). Powers: `pow_add`, `pow_mul`.",
   "Free monoid: `FreeMonoid α`, which is `List α` under append, with `FreeMonoid.lift`. Instances: `ℕ` under `+` (`AddMonoid ℕ`) and under `*`, `List α`, functions `α → α` under composition (`Function.End α`)."
  ],
  diff: "Mathlib carries `npow` (powers) as data with two equations, this entry defines powers; otherwise identical, including both halves of the identity axiom."
 }
},
cmon: {
 featured: ["m:and2", "f:cmon:nat"],
 name: "Commutative Monoids",
 summary: "A commutative monoid is a monoid whose operation is commutative: an associative, commutative operation with an identity. It is the structure of addition without subtraction, and the additive half of a semiring.",
 symbols: "None.",
 definitions: "Multiples $n\\cdot a$ (written $a^n$ in multiplicative notation); finite sums $\\sum_{i}a_i$, independent of order and bracketing; cancellative ($a\\circ c=b\\circ c\\imp a=b$); the Grothendieck group $K(M)$: pairs $( a,b)$ standing for $a-b$, with $( a,b)\\sim( c,d)$ iff $a\\circ d\\circ k=b\\circ c\\circ k$ for some $k$. Free commutative monoid on $X$: finite multisets of elements of $X$ under union, equivalently $\\N^{(X)}$ under addition.",
 axioms: [
  "$a\\circ b=b\\circ a$"
 ],
 theorems: [
  "Generalized commutativity: a product $a_1\\circ\\dots\\circ a_n$ is unchanged by any permutation of the factors, so finite sums $\\sum_{i\\in I}a_i$ over unordered index sets make sense.",
  "The free commutative monoid on $X$ is the monoid of finite multisets over $X$ (equivalently $\\N^{(X)}$, finitely supported functions $X\\to\\N$ under pointwise addition); on one generator it is $(\\N,+,0)$.",
  "Grothendieck group: every commutative monoid $M$ has a universal homomorphism into an abelian group $K(M)$, through which every homomorphism from $M$ into an abelian group factors; it is injective iff $M$ is cancellative. Applied to $(\\N,+)$ it produces $\\Z$.",
  "Dickson's lemma: every subset of $\\N^k$ (ordered coordinatewise) has finitely many minimal elements, so $\\N^k$ is partially well-ordered (no infinite descending chain and no infinite set of pairwise incomparable elements); hence every ideal (a subset $I$ with $I\\circ M\\subseteq I$) of a finitely generated commutative monoid is finitely generated.",
  "A finitely generated commutative monoid is finitely presented (Rédei 1965): finitely many generators and relations suffice, which fails for monoids in general.",
  "A finite commutative monoid is a group iff it is cancellative; in general its idempotents ($x\\circ x=x$) form a semilattice and the monoid is a semilattice of archimedean semigroups (Clifford), where archimedean means that any two elements divide powers of each other: for all $a,b$ some $a^n$ is a multiple of $b$."
 ],
 comments: [
  "The structure that [[sr]] is built on: a semiring is a commutative monoid $(S,+,0)$ carrying a second monoid $(S,\\cdot,1)$ that distributes over it. The box has two children in the tree, [[sr]] (add the second operation) and [[ag]] (add inverses), so that [[ag]] has two parents, this box and [[gr]].",
  "The passage from a commutative monoid to its Grothendieck group is the pattern behind the construction of $\\Z$ from $\\N$ ([[zz]]): pairs modulo an equivalence, with the extra factor $k$ in the equivalence needed only when the monoid is not cancellative.",
  "Commutative monoids are the natural home of counting: multisets, degrees of polynomials, $K$-theory (a branch of topology and algebra built on the Grothendieck group of the monoid of isomorphism classes of vector bundles under direct sum) and the additive structure of $\\N$ all live here.",
  "The free commutative monoid on $n$ generators, $\\N^n$, is where Dickson's lemma and Hilbert's basis theorem meet: monomial ideals of a polynomial ring (ideals generated by monomials $x_1^{a_1}\\cdots x_n^{a_n}$) correspond to upward-closed subsets of $\\N^n$ (sets containing, with each point, every coordinatewise larger point), and those are finitely generated."
 ],
 modelcomments: [
  "Every abelian group and every semilattice with a top element (a bounded semilattice; $(\\N,\\min)$ has no identity) is a commutative monoid; the models that are neither are the interesting ones: $(\\N,+,0)$, $(\\N,\\cdot,1)$, $(\\Z/n,\\cdot,1)$, the multisets, and the non-cancellative counters such as $\\{0,1,\\ge2\\}$."
 ],
 lean: {
  code: "class CommMonoid (M : Type u) extends Monoid M, CommSemigroup M\n-- additive twin, generated by to_additive:\nclass AddCommMonoid (M : Type u) extends AddMonoid M, AddCommSemigroup M",
  notes: [
   "File `Mathlib/Algebra/Group/Defs.lean`. `CommMonoid` adds `mul_comm` to `Monoid` through `CommSemigroup`, exactly the single axiom of this entry; `AddCommMonoid` is its additive twin and is the class that `Semiring` extends for addition, so the arrow from this box to [[sr]] is literally the `extends AddCommMonoid` of `NonUnitalNonAssocSemiring`. `CancelCommMonoid` adds cancellation.",
   "Finite sums and products over unordered index sets are `Finset.sum`/`Finset.prod` and `Multiset.sum`/`Multiset.prod` (`Mathlib/Algebra/BigOperators`), defined only for commutative monoids: generalized commutativity is built into the definition, with `Finset.prod_comm` and `Finset.prod_congr` as the working lemmas. The free commutative monoid is `Multiset α` under `+` (equivalently `α →₀ ℕ`, the finitely supported functions, with `Multiset.toFinsupp` the isomorphism). The Grothendieck group is the localization at the whole monoid: `Localization` and `Submonoid.LocalizationMap` (`Mathlib/GroupTheory/MonoidLocalization/Basic.lean`), with `Submonoid.LocalizationMap.lift` the universal property and `Localization.mk_eq_mk_iff` the equivalence of pairs including the extra factor $k$.",
   "Dickson's lemma is `Set.IsPWO.pi` (a product of partially well-ordered sets is partially well-ordered) in `Mathlib/Order/WellFoundedSet.lean`; finite generation is `Monoid.FG`/`AddMonoid.FG`. Rédei's theorem (finitely generated commutative monoids are finitely presented) is not in Mathlib."
  ],
  diff: "None in content. Mathlib keeps the multiplicative and additive versions as two classes linked by `to_additive`, whereas the entry writes one operation $\\circ$; and Mathlib's `Semiring` extends the additive class directly, which is the arrow drawn here."
 }
},
sr: {
 featured: ["m:N", "m:boolsr", "f:sr:trop"],
 name: "Semirings",
 summary: "A semiring is a commutative monoid under addition and a monoid under multiplication, with multiplication distributing over addition and zero annihilating.",
 symbols: "A second binary operation $\\cdot$ and constant $1$ (the monoid operation is now written $+$, its identity $0$).",
 definitions: "Numerals $2:=1+1$, …; powers $a^n$. Commutative: $a\\cdot b=b\\cdot a$; idempotent: $a+a=a$; semifield: every $a\\ne0$ has a multiplicative inverse. Homomorphisms preserve $+,\\cdot,0,1$.",
 axioms: [
  "$a+b=b+a$",
  "$(a\\cdot b)\\cdot c=a\\cdot(b\\cdot c)$,\\ $1\\cdot a=a=a\\cdot1$",
  "$a\\cdot(b+c)=a\\cdot b+a\\cdot c$ and $(a+b)\\cdot c=a\\cdot c+b\\cdot c$",
  "$0\\cdot a=0=a\\cdot 0$"
 ],
 theorems: [
  "$0$ and $1$ are unique.",
  "Generalized distributivity $a\\cdot\\sum b_i=\\sum a\\cdot b_i$.",
  "$\\N$ is the initial semiring: exactly one homomorphism $\\N\\to S$, $n\\mapsto n\\cdot1$.",
  "Binomial theorem $(a+b)^n=\\sum\\binom nk a^kb^{n-k}$ when $a\\cdot b=b\\cdot a$.",
  "Every semiring embeds in a ring iff its addition is cancellative ($a+c=b+c\\imp a=b$).",
  "Idempotent semirings ($a+a=a$) never do."
 ],
 comments: [
  "The last axiom must be postulated: without additive inverses it does not follow from the others ($\\N\\cup\\{\\infty\\}$ with $\\infty\\cdot0:=\\infty$ satisfies the rest). In a [[ri]] it is a theorem.",
  "The equational theory of commutative semirings is the set of polynomial identities true in $\\N$ and is decidable; adding exponentiation destroys finite axiomatizability (Tarski's high-school algebra problem, Wilkie 1980).",
  "The first-order theory is undecidable (it interprets that of [[mon]])."
 ],
 modelcomments: [
  "$\\N$ is the initial semiring: exactly one homomorphism $\\N\\to S$ for every semiring $S$. Hence the arrow to [[nn]].",
  "Models: $\\N$; the Boolean semiring $(\\{0,1\\},\\lor,\\land)$; the tropical semiring $(\\R\\cup\\{\\infty\\},\\min,+)$ of shortest paths; ideals of a ring; formal languages under union and concatenation."
 ],
 lean: {
  code: "class Distrib (R : Type u) extends Mul R, Add R where\n  left_distrib  : ∀ a b c : R, a * (b + c) = a * b + a * c\n  right_distrib : ∀ a b c : R, (a + b) * c = a * c + b * c\n\nclass MulZeroClass (M₀ : Type u) extends Mul M₀, Zero M₀ where\n  zero_mul : ∀ a : M₀, 0 * a = 0\n  mul_zero : ∀ a : M₀, a * 0 = 0\n\nclass Semiring (α : Type u) extends NonUnitalSemiring α, NonAssocSemiring α, MonoidWithZero α",
  notes: [
   "A semiring is assembled from small pieces: `AddCommMonoid α` (addition, with `add_comm`), `Monoid α` (multiplication), `Distrib α` and `MulZeroClass α`; the last two are exactly the two axiom groups this entry adds. The intermediate classes `NonUnitalSemiring` and `NonAssocSemiring` exist so that rings without `1` or without associativity can share theorems. `CommSemiring` adds `mul_comm`.",
   "Initiality of `ℕ`: every semiring has a cast `Nat.cast : ℕ → α` and the ring homomorphism `Nat.castRingHom α`, and `eq_natCast` says it is the only one. Binomial theorem: `add_pow` (for `CommSemiring`). Distributivity over finite sums: `Finset.mul_sum`, `Finset.sum_mul`.",
   "Instances: `ℕ`, the tropical semiring `Tropical`, formal languages `Language α` (union and concatenation), matrices over a semiring, `Bool`-valued relations as `Matrix`. Every ring is a semiring by `Ring.toSemiring`."
  ],
  diff: "Mathlib assembles the semiring from five smaller classes and keeps intermediate non-unital and non-associative variants; the resulting axioms are exactly this entry's, with commutativity of addition in `AddCommMonoid`."
 }
},
ri: {
 featured: ["m:Z", "m:z4", "f:ri:mn"],
 name: "Rings",
 summary: "A ring is a semiring with additive inverses: an abelian group under addition and a monoid under multiplication, with distributivity. Multiplication is not assumed commutative.",
 symbols: "None; $-a$ is defined.",
 definitions: "$-a$: the unique $b$ with $a+b=0$; $a-b:=a+(-b)$. Commutative ring; unit ($u\\cdot v=1=v\\cdot u$); zero divisor; integral domain (commutative, $0\\ne1$, no zero divisors); ideal; characteristic (least $n>0$ with $n\\cdot1=0$, else $0$).",
 axioms: [
  "$(\\forall a)(\\exists b)\\bo{a+b=0}$"
 ],
 theorems: [
  "$-a$ is unique; $-(-a)=a$; $(-a)\\cdot b=-(a\\cdot b)=a\\cdot(-b)$; $(-1)\\cdot(-1)=1$.",
  "$0\\cdot a=0$ and $a+b=b+a$ are now provable (expand $(1+1)(a+b)$ two ways and cancel), so the corresponding semiring axioms are redundant in a ring.",
  "Kernels of homomorphisms are exactly the ideals, and $R/\\ker\\varphi\\cong\\mathrm{im}\\,\\varphi$ (first isomorphism theorem).",
  "$\\Z$ is the initial ring.",
  "The characteristic of a ring without zero divisors is $0$ or a prime.",
  "Binomial theorem in commutative rings.",
  "A finite integral domain is a field.",
  "Krull: every nonzero ring has a maximal ideal."
 ],
 comments: [
  "Annihilation $0\\cdot a=0$ is now a theorem: $0\\cdot a=(0+0)\\cdot a=0\\cdot a+0\\cdot a$, then cancel. So are $(-a)\\cdot b=-(a\\cdot b)$ and $(-1)(-1)=1$.",
  "The first-order theory is undecidable: arithmetic is definable in $\\Z$, and undecidability passes to every theory of which $\\Z$ is a model (Tarski, Mostowski, Robinson 1953). Even the existential theory of $\\Z$ is undecidable (Hilbert's tenth problem; Matiyasevich 1970).",
  "The equational theory of commutative rings (polynomial identities over $\\Z$) is decidable, and ideal membership in finitely presented commutative rings is decidable by Gröbner bases; for non-commutative finitely presented rings the word problem is undecidable.",
  "A ring that is also a vector space is an [[aa]]."
 ],
 modelcomments: [
  "$\\Z$ is the initial ring; being an integral domain, it is reached by the arrow from [[ind]] to [[zz]]. Models: $\\Z$, $\\Z/n\\Z$, polynomial rings, matrix rings $M_n(R)$ (non-commutative for $n\\ge2$), endomorphisms of an abelian group."
 ],
 lean: {
  code: "class Ring (R : Type u) extends Semiring R, AddCommGroup R, AddGroupWithOne R",
  notes: [
   "The tree's single added axiom, additive inverses, arrives through `AddCommGroup R` (which brings `Neg R`, `Sub R` and `neg_add_cancel`); `AddGroupWithOne` adds the cast from `ℤ`. Because `Ring` still extends `Semiring`, the fields `zero_mul`, `mul_zero` and `add_comm` remain structure fields although they are provable from the rest: mathlib keeps redundant axioms as fields when that keeps the hierarchy uniform, and offers the constructor `Ring.ofMinimalAxioms` that proves them once. That constructor is mathlib's version of the minimal-axiom convention of this atlas.",
   "`CommRing` adds `mul_comm`. Theorems: `neg_neg`, `neg_mul`, `mul_neg`, `neg_one_mul`, `add_pow`; ideals are `Ideal R` (submodules of `R` over itself), quotients `R ⧸ I`, the first isomorphism theorem `RingHom.quotientKerEquivRange`; the initial map `Int.castRingHom R` is unique (`eq_intCast`); characteristic `ringChar R` and the predicate `CharP R p`.",
   "Instances: `ℤ`, `ZMod n`, `Matrix n n R`, polynomial rings `R[X]` (`Polynomial R`), the Gaussian integers `GaussianInt` (`ℤ[i]`)."
  ],
  diff: "Mathlib keeps the axioms `zero_mul`, `mul_zero` and `add_comm` as fields although they are provable once additive inverses exist (this entry lists them as theorems), and offers `Ring.ofMinimalAxioms` to build a ring from the minimal set."
 }
},
cr: {
 featured: [
  "m:Z",
  "m:z4",
  "f:cr:zx"
 ],
 name: "Commutative Rings",
 summary: "A commutative ring is a ring in which multiplication commutes: the setting of polynomials, of number theory and of algebraic geometry, and the scalars over which modules and algebras are taken.",
 symbols: "None.",
 definitions: "Ideal $I$ (closed under $+$ and under multiplication by any element); principal ideal $(a)$; prime ideal ($ab\\in P\\imp a\\in P\\lor b\\in P$); maximal ideal; quotient ring $R/I$; polynomial ring $R[x]$; unit group $R^\\times$; nilpotent element; local ring (one maximal ideal); Noetherian (every ideal finitely generated).",
 axioms: [
  "$a\\cdot b=b\\cdot a$"
 ],
 theorems: [
  "$R/I$ is a commutative ring for every ideal $I$; it is an integral domain iff $I$ is prime and a field iff $I$ is maximal.",
  "Every proper ideal lies in a maximal one (Zorn).",
  "Binomial theorem $(a+b)^n=\\sum\\binom nk a^kb^{n-k}$.",
  "The nilpotent elements form an ideal (the nilradical), the intersection of all prime ideals.",
  "Chinese remainder theorem: if $I+J=R$ then $R/(I\\cap J)\\cong R/I\\times R/J$.",
  "Hilbert's basis theorem: if $R$ is Noetherian so is $R[x]$; hence $\\Z[x_1,\\dots,x_n]$ and $K[x_1,\\dots,x_n]$ are Noetherian.",
  "Every commutative ring has a spectrum: the prime ideals form a topological space $\\mathrm{Spec}\\,R$ (Zariski), and $R$ is recovered from the affine scheme, the space together with its structure sheaf $\\mathcal O$, as the ring of global sections $\\mathcal O(\\mathrm{Spec}\\,R)$ (the space alone does not determine $R$: every field has a one-point spectrum); this is the bridge from algebra to geometry."
 ],
 comments: [
  "The box exists for two reasons: it is the parent shared by [[ind]] (add $0\\ne1$ and no zero divisors) and [[fi]] (add $0\\ne1$ and inverses), and its elements are the scalars of [[modu]] in the general theory, where a vector space is a module over a commutative ring that happens to be a field. Mathlib makes the same choice (\"Field extends CommRing, DivisionRing\").",
  "Commutativity is the axiom that makes ideals two-sided automatically and makes the quotient by a prime ideal a domain; without it the theory of rings is that of [[ri]], with left, right and two-sided ideals.",
  "Every commutative ring is a $\\Z$-algebra, and the polynomial ring $R[x]$ is the free commutative $R$-algebra on one generator."
 ],
 modelcomments: [
  "Models: $\\Z$, $\\Z/n$, $\\Q$, $\\R$, $K[x]$, $\\Z[i]$, $C(X)$ (continuous real functions on a space), the Boolean ring $\\mathcal P(X)$ with symmetric difference and intersection; a non-model: $M_n(R)$ for $n\\ge2$."
 ],
 lean: {
  code: "class CommRing (α : Type u) extends Ring α, CommMonoid α\n-- and the semiring-level version, CommSemiring extends Semiring, CommMonoid",
  notes: [
   "`CommRing` adds `mul_comm` to `Ring` by extending `CommMonoid` (so the multiplicative monoid is commutative), exactly the one axiom of this entry. Ideals are `Ideal R := Submodule R R`, quotients `R ⧸ I`, prime and maximal ideals `Ideal.IsPrime`, `Ideal.IsMaximal`, the spectrum `PrimeSpectrum R` with its Zariski topology, Noetherian rings `IsNoetherianRing` with Hilbert's basis theorem `Polynomial.isNoetherianRing`, the Chinese remainder theorem `Ideal.quotientInfRingEquivPiQuotient`, the nilradical `nilradical R` and `Ideal.radical`.",
   "This is the scalar type of `Algebra R A` and the default setting of `Module R M` in commutative algebra, as in the atlas's use of it for [[modu]], [[al]] and [[la]]. Instances: `ℤ`, `ZMod n`, `Polynomial R` for commutative `R`, `MvPolynomial σ R`, `ℚ`, `ℝ`, `ℂ`."
  ],
  diff: "None: the class, its position (between `Ring` and `Field`, above `IsDomain`) and its role as the ring of scalars are the ones adopted by this atlas on Mathlib's model."
 }
},
modu: {
 featured: [
  "f:modu:zn",
  "f:modu:rx",
  "f:modu:free"
 ],
 name: "Modules",
 summary: "A module is an abelian group on which a ring acts by scalar multiplication compatible with both structures: the common generalization of vector spaces (scalars a field), abelian groups (scalars $\\Z$) and ideals (scalars the ring itself).",
 symbols: "A second sort of variables (vectors $u,v,w$) with $\\oplus$ and $\\mathbf 0$; a mixed operation $R\\times M\\to M$ written $rv$.",
 definitions: "$-v$; linear combination; span; generating set; linearly independent set; basis (a linearly independent generating set); free module (one with a basis); submodule; quotient module $M/N$; linear map $T(ru\\oplus sv)=rT(u)\\oplus sT(v)$; kernel and image; direct sum; torsion element ($rv=\\mathbf0$ for some $r\\ne0$); finitely generated; rank of a free module.",
 axioms: [
  "The ring axioms on the scalar sort and the abelian group axioms on $(M,\\oplus,\\mathbf0)$",
  "$r(u\\oplus v)=ru\\oplus rv$",
  "$(r+s)v=rv\\oplus sv$",
  "$(r\\cdot s)v=r(sv)$",
  "$1v=v$"
 ],
 theorems: [
  "$0v=\\mathbf0$, $r\\mathbf0=\\mathbf0$, $(-1)v=-v$.",
  "Submodules are exactly the kernels, and $M/\\ker T\\cong\\mathrm{im}\\,T$.",
  "Not every module has a basis: $\\Z/2$ over $\\Z$ has none.",
  "A module is free iff it is a direct sum of copies of $R$.",
  "Over a commutative ring the rank of a free module is well defined.",
  "Over a principal ideal domain every submodule of a free module is free, and every finitely generated module is a direct sum of cyclic modules $R/(d_1)\\oplus\\dots\\oplus R/(d_k)\\oplus R^r$ with $d_1\\mid d_2\\mid\\dots$ (structure theorem); for $R=\\Z$ this classifies finitely generated abelian groups, for $R=K[x]$ it gives the rational and Jordan canonical forms of a linear operator.",
  "Over a field every module is free (every vector space has a basis): this is the axiom that [[vs]] adds and the reason linear algebra is simpler than module theory.",
  "Hom and tensor, for commutative $R$: $\\mathrm{Hom}_R(M,N)$ is again an $R$-module (over a noncommutative ring it is only an abelian group unless bimodule structure is given).",
  "$M\\otimes_RN$ exists with its universal property and $M\\otimes_RR\\cong M$, for commutative $R$; over a noncommutative ring the tensor product pairs a right module with a left module."
 ],
 comments: [
  "Two parents: [[ag]] for the vectors and [[ri]] for the scalars; the arrow into [[vs]] then adds only one axiom, that the scalars form a field. [[al]] and [[la]] descend from here as well, since an algebra needs a module and a compatible product, not a field.",
  "The word \"module\" hides several familiar things: an abelian group is a $\\Z$-module ($nv:=v\\oplus\\dots\\oplus v$), an ideal of $R$ is a submodule of $R$, a vector space with a chosen operator $T$ is a $K[x]$-module ($xv:=Tv$), and a representation of a group $G$ over $K$ is a $K[G]$-module.",
  "Left, right and bimodules differ when $R$ is not commutative; the entry treats left modules, and the theorems about rank and the structure theorem assume commutativity or a PID as stated."
 ],
 modelcomments: [
  "Models: $\\Z/n$ and $\\Q$ over $\\Z$; $R^n$ and $R[x]$ over $R$; any ideal of $R$; $K[x]$ acting on $K^n$ through a matrix; $\\Z^n$ (free) and $\\Z/2$ (not free) over $\\Z$."
 ],
 lean: {
  code: "class Module (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] extends DistribMulAction R M where\n  add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x\n  zero_smul : ∀ x : M, (0 : R) • x = 0\n-- submodules, quotients, free modules, finite generation, the structure theorem over a PID:\nstructure Submodule (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] [Module R M] extends AddSubmonoid M, SubMulAction R M\ndef Module.Free (R M) : Prop := ∃ (I : Type v), Nonempty (Basis I R M)\ntheorem Module.equiv_free_prod_directSum (R M) [CommRing R] [IsPrincipalIdealRing R] [IsDomain R] [Module.Finite R M] :\n    ∃ (n : ℕ) (ι : Type) (_ : Fintype ι) (p : ι → R) (_ : ∀ i, Irreducible (p i)) (e : ι → ℕ),\n      Nonempty (M ≃ₗ[R] (Fin n →₀ R) × ⨁ i, R ⧸ Ideal.span {p i ^ e i})",
  notes: [
   "`Module` is the class corresponding to this box, and it is more general still: the scalars may be any semiring and the vectors any additive commutative monoid (semimodules), so `ℕ`-modules are additive monoids and `ℤ`-modules are additive groups (`AddCommGroup.toIntModule`), which is how the atlas's remark \"an abelian group is a `ℤ`-module\" becomes an instance. `Submodule`, `M ⧸ N` (`Submodule.Quotient`), linear maps `M →ₗ[R] N`, `Module.Free`, `Module.Finite`, `Module.rank`, torsion `Submodule.torsion` and the structure theorem over a PID (`Module.equiv_free_prod_directSum`, `Mathlib/LinearAlgebra/FreeModule/PID.lean`) are all present.",
   "Instances: `R` over itself (`Semiring.toModule`), `ι → R`, `ι →₀ R` (the free module `Finsupp`), `Polynomial R`, `Ideal R`, `AddCommGroup` over `ℤ`, and `Module (Polynomial K) V` for a vector space with an endomorphism (`Module.AEval`)."
  ],
  diff: "Mathlib's modules are over semirings and its \"vectors\" need only be an additive commutative monoid; the atlas's box asks for a ring and an abelian group, the classical notion. The redundancy noted in this entry's theorems (`0 • v = 0` follows over a ring) is a structure field in Mathlib for the semiring case, with `Module.ofMinimalAxioms` for rings; left, right and bimodules are `Module R M`, `Module Rᵐᵒᵖ M` and both, with the opposite ring rather than separate classes."
 }
},
of: {
 featured: [
  "m:Q",
  "m:R",
  "f:of:hr"
 ],
 name: "Ordered Fields",
 summary: "An ordered field is a field with a linear order compatible with addition and with multiplication by positive elements: the fields in which \"positive\", \"absolute value\" and \"bounded\" make sense.",
 symbols: "The binary relation $<$.",
 definitions: "$a\\le b:=a<b\\lor a=b$; positive ($0<a$); $|a|:=a$ if $a\\ge0$, else $-a$; intervals; bounded set, upper bound, least upper bound (supremum); Archimedean: for every $a$ some numeral $n$ exceeds $a$; the positive cone $P=\\{a:0<a\\}$, from which $<$ is recovered ($a<b:\\equiv b-a\\in P$).",
 axioms: [
  "$<$ is a strict linear order: irreflexive, transitive, and $a<b\\lor a=b\\lor b<a$",
  "$a<b\\imp a+c<b+c$",
  "$\\bo{0<a}\\land\\bo{0<b}\\imp0<a\\cdot b$"
 ],
 theorems: [
  "$0<1$.",
  "Squares are non-negative, $a^2\\ge0$; hence $-1$ is not a square, the characteristic is $0$, and $\\Q$ embeds as an ordered subfield: every ordered field contains [[qq]].",
  "$|ab|=|a|\\,|b|$, the triangle inequality $|a+b|\\le|a|+|b|$, and $a<b\\imp -b<-a$; $0<a<b\\imp0<b^{-1}<a^{-1}$.",
  "Artin--Schreier: a field can be ordered iff $-1$ is not a sum of squares (it is \"formally real\").",
  "The orderings correspond to the positive cones.",
  "An Archimedean ordered field embeds in $\\R$.",
  "A non-Archimedean one contains infinitesimals (elements $0<\\varepsilon<1/n$ for all $n$), as the hyperreals do.",
  "Dedekind completeness (every bounded set has a supremum) implies the Archimedean property and characterizes $\\R$ ([[rr]]).",
  "Cauchy completeness alone does not."
 ],
 comments: [
  "The box collects the order axioms that were previously repeated on the two arrows into [[rr]] and [[qq]]; now [[rr]] adds only the least upper bound axiom and [[qq]] only minimality (Mathlib: \"LinearOrderedField\", with \"ConditionallyCompleteLinearOrderedField\" above it).",
  "An ordered field is never algebraically closed ($x^2+1$ has no root), so this box and [[cc]] are the two incompatible directions out of [[fi]]; the real closed fields (ordered, every positive element has a square root, and every odd-degree polynomial has a root) are the ordered fields whose theory is complete and decidable (Tarski).",
  "Ordered rings and ordered abelian groups are the same idea one and two steps down; the atlas keeps only the field-level box."
 ],
 modelcomments: [
  "Models: $\\Q$, $\\R$, the real algebraic numbers, $\\Q(\\sqrt2)$ with either of its two orderings, the rational functions $\\R(x)$ ordered by behavior at infinity (non-Archimedean), the hyperreals; non-models: $\\C$, every finite field."
 ],
 lean: {
  code: "-- No bundled ordered-field class: an ordered field is a field with a linear order and a mixin,\nvariable (R : Type*) [Field R] [LinearOrder R] [IsStrictOrderedRing R]\n-- where the mixins are (Mathlib/Algebra/Order/Ring/Defs.lean)\nclass IsOrderedRing (R : Type*) [Semiring R] [PartialOrder R] extends\n    IsOrderedAddMonoid R, ZeroLEOneClass R, PosMulMono R, MulPosMono R\nclass IsStrictOrderedRing (R : Type*) [Semiring R] [PartialOrder R] extends\n    IsOrderedCancelAddMonoid R, ZeroLEOneClass R, Nontrivial R, PosMulStrictMono R, MulPosStrictMono R\n-- further mixins:\nclass Archimedean (R) [AddCommMonoid R] [PartialOrder R] : Prop\nclass IsRealClosed (R : Type*) [Field R] : Prop extends IsSemireal R   -- Mathlib/FieldTheory/IsRealClosed/Basic.lean",
  notes: [
   "An ordered field is a `Field` with a `LinearOrder` and the mixin `IsStrictOrderedRing`, which says that addition is monotone and products of positives are positive; The mixins `IsOrderedRing` and `IsStrictOrderedRing` apply to any ordered semiring, the ordered ring boxes this atlas chose not to draw. The Archimedean property is the mixin `Archimedean`. Real closed fields are the class `IsRealClosed` in `Mathlib/FieldTheory/IsRealClosed/Basic.lean` (a field that is semireal, in which every element or its negative is a square, and in which every odd-degree polynomial has a root; `IsRealClosed.of_linearOrderedField` builds it from an ordered field with these two properties), present in the Mathlib version used here, though the Artin–Schreier theorem and the decidability of the theory are not formalized. The child box [[rr]] adds `ConditionallyCompleteLinearOrder` (the bundled class `ConditionallyCompleteLinearOrderedField` no longer exists).",
   "Theorems: `zero_lt_one`, `sq_nonneg`, `abs_mul`, `abs_add_le`, `inv_strictAnti₀`, `IsStrictOrderedRing.toCharZero` (characteristic zero), the embedding of `ℚ` as `Rat.castHom` with `Rat.cast_strictMono`, and `Archimedean.floorRing`. Instances: `ℚ`, `ℝ`, `RatFunc`? (ordered by a chosen ordering, not an instance), the hyperreals `Hyperreal` (`Mathlib/Analysis/Hyperreal`? in `Mathlib/Analysis/SpecificLimits`?) as an ultrapower `Hyperreal := Germ (hyperfilter ℕ) ℝ`."
  ],
  diff: "Mathlib's ordered-field hierarchy is five classes deep where the atlas has one box; the atlas's three axioms are spread over `IsOrderedAddMonoid` (compatibility with `+`), `IsOrderedRing` (products of non-negatives) and `LinearOrder` (totality). Mathlib orders by `≤` with `<` derived, the atlas by `<` with `≤` derived. `Archimedean` is a mixin in Mathlib and a definition in the atlas; the atlas's positive-cone formulation is not in current Mathlib (the constructor `LinearOrderedField.mkOfPositiveCone` went with the bundled ordered-field classes)."
 }
},
ind: {
 featured: ["m:Z", "f:ind:zi", "f:ind:zx"],
 name: "Integral Domains",
 summary: "An integral domain is a commutative ring with $0\\ne1$ in which a product of nonzero elements is nonzero: the rings in which one can cancel, and the rings that sit inside fields.",
 symbols: "None.",
 definitions: "Divisibility $a\\mid b:=(\\exists c)\\bo{b=a\\cdot c}$; unit; associates; irreducible element (no factorization into two non-units); prime element ($p\\mid ab\\imp p\\mid a\\lor p\\mid b$); greatest common divisor. Field of fractions $\\mathrm{Frac}(D)$: pairs $a/b$, $b\\ne0$, modulo $a/b\\sim c/d:\\equiv ad=bc$. Principal ideal domain (every ideal is $(a)$), unique factorization domain, Euclidean domain (division with remainder for some size function).",
 axioms: [
  "$0\\ne1$",
  "$a\\cdot b=0\\imp\\bo{a=0\\lor b=0}$ (no zero divisors)"
 ],
 theorems: [
  "Cancellation: $a\\ne0\\land a\\cdot b=a\\cdot c\\imp b=c$; conversely a commutative ring with $0\\ne1$ and cancellation is an integral domain.",
  "The characteristic is $0$ or a prime.",
  "A finite integral domain is a field (multiplication by $a\\ne0$ is injective, hence surjective).",
  "Every integral domain embeds in its field of fractions, the smallest field containing it, and any embedding into a field factors through it.",
  "If $D$ is an integral domain so is $D[x]$, with $\\deg(fg)=\\deg f+\\deg g$.",
  "A nonzero polynomial of degree $n$ over $D$ has at most $n$ roots.",
  "Euclidean $\\Rightarrow$ principal ideal $\\Rightarrow$ unique factorization $\\Rightarrow$ prime and irreducible coincide.",
  "$\\Z$, $\\Z[i]$ and $F[x]$ are Euclidean, $\\Z[x]$ is a UFD but not a PID, $\\Z[\\sqrt{-5}]$ is neither ($6=2\\cdot3=(1+\\sqrt{-5})(1-\\sqrt{-5})$)."
 ],
 comments: [
  "$\\Z$ is the initial integral domain as well as the initial ring: the unique homomorphism $\\Z\\to R$ exists for every ring $R$, so in particular for every integral domain. This is why [[zz]] hangs from this box by the arrow Specialize: initial ring, with the three axioms of this entry among its theorems.",
  "$R/I$ is an integral domain iff $I$ is a prime ideal, and a field iff $I$ is maximal; so the integral domains are exactly the subrings of fields, and the quotients of commutative rings by prime ideals.",
  "The class is closed under subrings and under localizations (in particular under passage to the field of fractions) but not under quotients or products: $\\Z\\times\\Z$ has $(1,0)(0,1)=0$. It is neither a variety nor a quasivariety, since quasivarieties are closed under products: the axiom $ab=0\\imp a=0\\lor b=0$ has a disjunction in its conclusion.",
  "Every ordered ring is an integral domain, since $a,b>0$ gives $ab>0$; this is why $\\Z$ and every ordered field belong here.",
  "The term is Kronecker's \"Integritätsbereich\"; the modern definition and the ideal-theoretic hierarchy (Euclidean, principal, factorial, Dedekind, Noetherian) are Noether's."
 ],
 modelcomments: [
  "Models: $\\Z$, $\\Z[i]$, $\\Z[x]$, $F[x]$ for any field $F$, every field, the ring of integers of a number field; $\\Z/n$ is an integral domain iff $n$ is prime, and then it is the field $GF(n)$."
 ],
 lean: {
  code: "class IsDomain (α : Type u) [Semiring α] extends IsCancelMulZero α, Nontrivial α : Prop",
  notes: [
   "Not a structure but a `Prop`-valued mixin on top of an existing ring instance, the Lean form of a thin arrow: `Nontrivial α` is the axiom `0 ≠ 1` and `IsCancelMulZero α` is cancellation by nonzero elements on both sides, equivalent for rings to the absence of zero divisors (`NoZeroDivisors`, `mul_eq_zero`). An integral domain in the sense of this entry is `[CommRing R] [IsDomain R]`; mathlib's `IsDomain` omits commutativity on purpose so that division rings and other noncommutative domains are covered.",
   "Theorems: `mul_left_cancel₀`, `mul_right_cancel₀`; the field of fractions `FractionRing R` with the class `IsFractionRing R K` and its universal property `IsFractionRing.lift`; polynomials over a domain form a domain (instance on `Polynomial R`) with `Polynomial.natDegree_mul`; finite domains are fields, `Finite.isDomain_to_isField`; prime ideals `Ideal.IsPrime` and `Ideal.Quotient.isDomain_iff_prime`; characteristic zero or prime, `CharP.char_is_prime_or_zero`.",
   "The hierarchy: `EuclideanDomain`, `IsPrincipalIdealRing`, `UniqueFactorizationMonoid`, with the instances `EuclideanDomain.instIsPrincipalIdealRing` and `PrincipalIdealRing.to_uniqueFactorizationMonoid`; `ℤ`, `ℤ[i]` and `K[X]` are Euclidean domains in mathlib. Instances of `IsDomain`: `ℤ`, `ZMod p` for prime `p`, every field, `R[X]` for a domain `R`."
  ],
  diff: "Mathlib's `IsDomain` is a mixin that does not include commutativity, so the atlas's box is `CommRing` + `IsDomain`; the atlas's arrow adds two axioms to `Commutative Rings`, Mathlib's mixin adds the same two (`Nontrivial` and cancellation) to any semiring."
 }
},
dr: {
 featured: ["m:H", "m:Q"],
 name: "Division Rings",
 summary: "A division ring is a nontrivial ring in which every nonzero element has a multiplicative inverse; commutativity is not assumed.",
 symbols: "None; $a^{-1}$ is defined.",
 definitions: "$a^{-1}$ for $a\\ne0$: the unique $b$ with $a\\cdot b=1$. Because multiplication need not commute, $a/b$ is avoided. The center $\\{c:(\\forall a)\\,c\\cdot a=a\\cdot c\\}$ is a field.",
 axioms: [
  "$0\\ne1$",
  "$(\\forall a)\\bo{a\\ne0\\imp(\\exists b)\\bo{a\\cdot b=1}}$"
 ],
 theorems: [
  "The inverse is two-sided and unique: $a\\cdot b=1\\imp b\\cdot a=1$, and $(a\\cdot b)^{-1}=b^{-1}\\cdot a^{-1}$.",
  "No zero divisors: $a\\cdot b=0\\imp\\bo{a=0\\lor b=0}$.",
  "Cancellation on either side.",
  "The center is a field, and the division ring is a vector space over it.",
  "The only ideals are $0$ and the whole ring.",
  "Wedderburn (1905): every finite division ring is a field."
 ],
 comments: [
  "Right inverses are automatically two-sided: if $ab=1$ and $bc=1$ then $a=a(bc)=(ab)c=c$. There are no zero divisors.",
  "Matrix rings $M_n(\\R)$, $n\\ge2$, have zero divisors and are not division rings.",
  "The first-order theory is undecidable, since it contains the theory of [[fi]] and $\\Q$ is a model."
 ],
 modelcomments: [
  "Also called skew fields. The standard non-commutative model is [[hh]]. Every finite division ring is a field (Wedderburn 1905); every finite-dimensional division algebra over $\\R$ is $\\R$, $\\C$ or $\\Hq$ (Frobenius 1878)."
 ],
 lean: {
  code: "class DivisionRing (K : Type u) extends Ring K, DivInvMonoid K, Nontrivial K, NNRatCast K, RatCast K where\n  mul_inv_cancel : ∀ (a : K), a ≠ 0 → a * a⁻¹ = 1\n  inv_zero : (0 : K)⁻¹ = 0\n  -- further fields fix how ℚ is cast into K",
  notes: [
   "The two added axioms of this entry, `Nontrivial K` (`0 ≠ 1`) and a right inverse for nonzero elements, plus one design decision: `⁻¹` is a total function and `0⁻¹ = 0` is an axiom, so that `a / b := a * b⁻¹` is defined everywhere and `x / 0 = 0`. This costs nothing (the theorems that need `b ≠ 0` say so) and spares every statement a side condition.",
   "Theorems: the inverse is two-sided, `inv_mul_cancel₀`; `mul_inv_rev`; `inv_inv`; no zero divisors, since every division ring is an `IsDomain` (`DivisionRing.isDomain`); the center is a field (`Subring.center`, with `IsSimpleRing.isField_center` (a division ring is a simple ring)... the field structure via `IsSimpleRing.isField_center`); Wedderburn's little theorem, `littleWedderburn` in `Mathlib/RingTheory/LittleWedderburn.lean`: a finite division ring is commutative.",
   "Instances: the fields `ℚ`, `ℝ`, `ℂ`, and the quaternions `Quaternion ℝ` (notation `ℍ[ℝ]`), whose division-ring instance is in `Mathlib/Analysis/Quaternion.lean` together with the norm."
  ],
  diff: "Mathlib's inverse is total with `0⁻¹ = 0` as an axiom, and division `a / b := a * b⁻¹` is data; this entry keeps $a^{-1}$ defined for $a\\ne0$ only. The cast of `ℚ` into every division ring is a structure field in Mathlib and a theorem here."
 }
},
fi: {
 featured: ["m:gf2", "m:gf3", "m:Q"],
 name: "Fields",
 summary: "A field is a commutative ring with $0\\ne1$ in which every nonzero element has a multiplicative inverse, equivalently a division ring whose multiplication commutes: two abelian groups, one under addition and one under multiplication of nonzero elements, linked by distributivity.",
 symbols: "None; $a/b$ is defined.",
 definitions: "$a/b:=a\\cdot b^{-1}$ for $b\\ne0$; $a^n$ for $n\\in\\Z$. Characteristic ($0$ or a prime). Subfield; prime field (the smallest subfield: $\\Q$ or $\\Z/p\\Z$); extension $F\\supseteq K$ and degree $[F:K]$, the dimension of $F$ as a $K$-vector space. Ordered field: see [[of]]. Algebraically closed: every non-constant polynomial has a root.",
 axioms: [
  "From commutative rings: $0\\ne1$ and $(\\forall a)\\bo{a\\ne0\\imp(\\exists b)\\bo{a\\cdot b=1}}$.",
  "From division rings: $a\\cdot b=b\\cdot a$. Either route gives the same theory."
 ],
 theorems: [
  "$a/b$ is well defined and $a/b+c/d=(ad+bc)/bd$, $(a/b)(c/d)=ac/bd$ for $b,d\\ne0$.",
  "The characteristic is $0$ or a prime $p$.",
  "The prime field is $\\Q$ or $\\Z/p$; in characteristic $p$, $(a+b)^p=a^p+b^p$ (Frobenius).",
  "A nonzero polynomial of degree $n$ has at most $n$ roots.",
  "Every finite subgroup of $F^\\times$ is cyclic.",
  "A finite field has $p^n$ elements, and for each $p^n$ there is exactly one up to isomorphism, $GF(p^n)$.",
  "Every field has an algebraic closure, unique up to isomorphism (Steinitz 1910).",
  "Fermat: $a^q=a$ for every $a$ in the field with $q$ elements."
 ],
 comments: [
  "Equivalently: $(F,+,0)$ and $(F\\setminus\\{0\\},\\cdot,1)$ are abelian groups and $\\cdot$ distributes over $+$, a \"double group\". Iterating the idea gives [[df]] and [[tf]].",
  "The first-order theory of fields is undecidable: $\\Z$ is definable inside $\\Q$ (J. Robinson 1949). Important special classes have complete decidable theories: algebraically closed fields of fixed characteristic, real closed fields (Tarski 1948). The common theory of all finite fields is decidable but not complete (Ax 1968): its models already differ in characteristic.",
  "Three specialization arrows leave this box: [[qq]] is the prime field of characteristic $0$; [[rr]] the complete ordered field; [[cc]] the algebraically closed field of characteristic $0$ and continuum cardinality."
 ],
 modelcomments: [
  "Models: $\\Q$, $\\R$, $\\C$, $\\Z/p\\Z$, the finite fields $GF(p^n)$ (exactly one for each prime power; Galois, Moore 1893), $p$-adic numbers, algebraic numbers, rational functions."
 ],
 lean: {
  code: "class Field (K : Type u) extends CommRing K, DivisionRing K",
  notes: [
   "One line: a field is a commutative ring that is a division ring, the two parents of the box joined by `extends`. `Semifield` is the version without additive inverses. `IsField R` is the `Prop` version, saying that an existing commutative ring has inverses, with `IsField.toField` converting (noncomputably, by choosing the inverses).",
   "Theorems: characteristic `ringChar K`, `CharP.char_is_prime_or_zero`; the Frobenius map `frobenius K p`; a polynomial has at most `degree` many roots, `Polynomial.card_roots'`; finite subgroups of `Kˣ` are cyclic, `subgroup_units_cyclic`; finite fields have `p ^ n` elements, `FiniteField.card`, and `GaloisField p n` is the one of that size, unique by `GaloisField.algEquivGaloisField`; algebraic closures `AlgebraicClosure K`, with `IsAlgClosed` and `IsAlgClosure`, unique by `IsAlgClosure.equiv`.",
   "Instances: `ℚ`, `ℝ`, `ℂ`, `ZMod p` for prime `p`, `GaloisField p n`, rational functions `RatFunc K`, `AlgebraicClosure K`."
  ],
  diff: "Identical: `Field extends CommRing, DivisionRing` is the pair of parents this atlas adopted from Mathlib. Mathlib adds `Semifield` (no additive inverses) below, which the atlas omits."
 }
},
df: {
 featured: ["m:d3", "f:df:d4", "f:df:d7"],
 name: "Double Fields",
 summary: "A double field is a finite set with three operations $\\Delta,+,\\cdot$ and identities $\\infty,0,1$ such that $(D,\\Delta,+)$ is a field and $(D\\setminus\\{\\infty\\},+,\\cdot)$ is a field. A specific structure.",
 symbols: "Binary $\\Delta$; constant $\\infty$. Convention: $\\infty\\cdot a=a\\cdot\\infty=\\infty$, since function symbols are total.",
 definitions: "Outer field $(D,\\Delta,\\infty,+,0)$: $\\Delta$ is its addition with zero $\\infty$, $+$ its multiplication with unit $0$. Inner field $(D\\setminus\\{\\infty\\},+,0,\\cdot,1)$. Finiteness: \"$D$ has exactly $n$ elements\" for some $n$.",
 axioms: [
  "The field axioms for $(D,\\Delta,\\infty,+,0)$",
  "The field axioms for $(D\\setminus\\{\\infty\\},+,0,\\cdot,1)$, all quantifiers relativized to $a\\ne\\infty$",
  "$(\\forall a)\\bo{\\infty+a=\\infty}$",
  "Totalization: $(\\forall a)\\bo{\\infty\\cdot a=\\infty\\land a\\cdot\\infty=\\infty}$, the absorption convention that extends the inner multiplication to the excluded element so that $\\cdot$ is a total function symbol",
  "Finiteness: $D$ has exactly $n$ elements, for some $n$. This is a semantic restriction (or one sentence for each fixed $n$), not a single first-order axiom: if the class has arbitrarily large finite members, as it does when there are infinitely many Mersenne primes, then by compactness no first-order axiom set admits all of them and excludes every infinite model."
 ],
 theorems: [
  "The group $(D\\setminus\\{\\infty\\},+)$ is cyclic (multiplicative group of a finite field) and elementary abelian (additive group of the inner field), hence of prime order $p$.",
  "$p+1$ is a prime power, so $p+1=2^m$: $p$ is a Mersenne prime, or $p=2$.",
  "Every double field has $p+1$ elements for such a $p$. For $p=3$ ($|D|=4$) and for the trivial case $p=2$ ($|D|=3$) there is exactly one; in general the inner multiplication is determined by the choice of its unit, which can be any of the $p-1$ generators of the cyclic group, and two choices give isomorphic double fields iff an automorphism of the outer field (a power of Frobenius, $m$ of them) carries one to the other, so there are $(p-1)/m=(2^m-2)/m$ double fields with $2^m$ elements up to isomorphism: $1,2,6,18,\\dots$ for $m=2,3,5,7,\\dots$",
  "The outer field is $GF(2^m)$ (or $GF(3)$ in the trivial case) and the inner field is $GF(p)$; both are determined by $|D|$, although for $m\\ge3$ the way they are glued is not."
 ],
 comments: [
  "Adding a fourth operation gives [[tf]], where the same argument leaves exactly one possibility, $4\\supset3\\supset2$, and that one exists; a fifth operation ([[qf]]) is inconsistent."
 ],
 modelcomments: [
  "**Classification.** The group $(D\\setminus\\{\\infty\\},+)$ is both the multiplicative group of the outer field, hence cyclic, and the additive group of the inner field $GF(q)$, hence elementary abelian $(\\Z/p)^n$. Cyclic and elementary abelian forces $n=1$: $q=p$ is prime and $p+1$ is a prime power, so $p+1=2^m$ and $p$ is a Mersenne prime, or $p=2$ (the trivial 3-element case). Conversely each Mersenne prime gives double fields by transporting the cyclic group structure, $(2^m-2)/m$ of them up to isomorphism, one for each orbit of generators under the Frobenius automorphisms.",
  "Infinitely many finite double fields exist iff there are infinitely many Mersenne primes, which is open (52 are known).",
  "For sizes $3$ and $4$ the theory with the size fixed is categorical; for size $8$ it has two models, for size $32$ six. It is decidable for each fixed size, and the family is specific in the sense that it is determined by the Mersenne primes."
 ],
 lean: {
  code: "-- Not in mathlib. A faithful statement, keeping the standard names 0, 1 for the outer field\n-- (this atlas writes its zero as ∞ and its unit as 0) and putting the inner field on the nonzero elements:\nstructure DoubleField (D : Type u) [Field D] where\n  inner : Field {x : D // x ≠ 0}\n  compat : letI := inner; ∀ a b : {x : D // x ≠ 0}, ((a + b : {x : D // x ≠ 0}) : D) = (a : D) * b",
  notes: [
   "Neither double fields nor triple fields exist in mathlib. The structure above says: the outer field is `D`; the inner field lives on the subtype of nonzero elements; the inner addition is the outer multiplication. The absorbing law `∞ + a = ∞` of the entry is the outer `zero_mul`, so it needs no separate field.",
   "The classification of the entry would be formalized from `FiniteField.card` (the sizes are prime powers), `ZMod.instField`, `GaloisField 2 m` and the fact that `(ZMod p)ˣ` and the additive group `ZMod p` are cyclic (`ZMod.isCyclic_units_prime` for the units, and `ZMod` itself); the existence for a Mersenne prime transports the field structure of `ZMod p` along a group isomorphism `Multiplicative (ZMod p) ≃* (GaloisField 2 m)ˣ`. Mersenne primes themselves are in mathlib as `mersenne p` with the Lucas--Lehmer test `LucasLehmer`."
  ],
  diff: "Not in Mathlib; the entry proposes the structure to add."
 }
},
tf: {
 featured: ["m:t4"],
 name: "Triple Fields",
 summary: "A triple field is a finite set with four operations and three nested field structures: the whole set is a field, its nonzero elements form a field whose addition is the first multiplication, and the nonzero elements of that field form a third field in the same way. Exactly one exists, on four elements: $GF(4)\\supset GF(3)\\supset GF(2)$.",
 symbols: "Binary $\\nabla$; constant $\\infty_2$.",
 definitions: "Outer field $(T,\\nabla,\\infty_2,\\Delta,\\infty)$; middle field $(T\\setminus\\{\\infty_2\\},\\Delta,\\infty,+,0)$; inner field $(T\\setminus\\{\\infty_2,\\infty\\},+,0,\\cdot,1)$. Nothing ties the three fields together beyond the sharing of operations: the multiplication of each is the addition of the next.",
 axioms: [
  "The field axioms for each of the three structures, relativized as for double fields",
  "Totalization at every level: each excluded element absorbs under the later operations, $\\infty_2+a=\\infty_2=a+\\infty_2$, $\\infty_2\\cdot a=\\infty_2=a\\cdot\\infty_2$ and, for $a\\ne\\infty_2$, $\\infty\\cdot a=\\infty=a\\cdot\\infty$ (the outermost excluded element wins), so that all four symbols are total functions",
  "Finiteness, in the sense of the double-field entry"
 ],
 theorems: [
  "The middle field is a double field, so by the double-field counting it has $p+1$ elements with $p$ prime and $p+1$ a prime power: $p+1=2^m$ with $p$ a Mersenne prime, or $p=2$.",
  "The outer field has one element more, $2^m+1$ or $4$, and its nonzero elements form a cyclic group that must be the additive group of the middle field, which is elementary abelian; cyclic and elementary abelian forces prime order, so $2^m$ would have to be prime, which happens only for $m=1$, that is $p=1$, not a prime. The only case left is $p=2$: middle field $GF(3)$ on three elements, outer field with four elements.",
  "That case exists: $GF(4)$ has multiplicative group $C_3$, which is the additive group of $GF(3)$, whose multiplicative group $C_2$ is the additive group of $GF(2)$. Each of the three fields is a field by transport of structure, so no distributive law can fail between them. The triple field on four elements is tabulated as a model; the two generators of $C_3$ give isomorphic structures (the Frobenius automorphism of $GF(4)$ exchanges them), so the model is unique up to isomorphism.",
  "The theory is therefore consistent and categorical: exactly one model, with four elements. A fourth nested field (a quadruple field) is impossible, since it would need a field with five elements whose cyclic multiplicative group $C_4$ is the additive group of $GF(4)$, which is $C_2\\times C_2$; so the chain of nested fields ends here."
 ],
 comments: [
  "The counting argument that bounds double fields leaves exactly one case for triple fields, $4\\supset3\\supset2$, and that case exists. Since each nested field only has to be a field on its own set, with the previous multiplication as its addition, there is no interaction between the distributive laws of different levels to obstruct it.",
  "In the arrow typing of the tree this is a thick arrow (new symbols and axioms) whose target is a single structure: a dead end by categoricity rather than by inconsistency. The next step, [[qf]], is inconsistent.",
  "The sedenions, the doubling of [[oo]], are a dead end of a different kind: consistent as an algebra, but with zero divisors."
 ],
 modelcomments: [
  "The unique model has carrier $\\{A,B,C,D\\}$: $(T,\\nabla,\\Delta)\\cong GF(4)$ with zero $A$ and unit $B$; $(\\{B,C,D\\},\\Delta,+)\\cong GF(3)$ with zero $B$ and unit $C$; $(\\{C,D\\},+,\\cdot)\\cong GF(2)$ with zero $C$ and unit $D$. The excluded elements absorb under the later operations so that all four symbols are total functions."
 ],
 lean: {
  code: "/-- A triple field on a field T: a double field whose inner field carries a double field. -/\nstructure TripleField (T : Type*) [Field T] where\n  middle : DoubleField T\n  inner  : @DoubleField {x : T // x ≠ 0} middle.inner\n\n/-- Every finite triple field has exactly four elements (the atlas's counting argument). -/\nproof_wanted TripleField.card_eq_four (T : Type*) [Field T] [Finite T] (h : TripleField T) :\n    Nat.card T = 4",
  notes: [
   "Not in Mathlib. The structure is defined in `MathTree/TripleField.lean` on top of `DoubleField`; the statement that every finite triple field has four elements is recorded with `proof_wanted` (a statement without proof, which elaborates but proves nothing), and the existence of the four-element model is checked by the lookup tables rather than in Lean.",
   "Mathlib ingredients for a future proof: `IsCyclic` for the unit group of a finite field, `ZMod.card`, `FiniteField.card`, and the additive structure of a finite field as a vector space over its prime field."
  ],
  diff: "The atlas states the theory with four total operations and relativized field axioms; the Lean structure nests two `DoubleField` structures, so the inner carrier is a subtype. Nothing about triple fields is proved in Lean on either side; the Lean file only fixes the definition and the open statement."
 }
},
qf: {
 name: "Quadruple Fields",
 summary: "A quadruple field would be a finite set with five operations and four nested field structures, each multiplication serving as the next addition. None exists: the axioms are inconsistent, so the chain of nested fields ends after three.",
 symbols: "Binary $\\square$; constant $\\infty_3$.",
 definitions: "Outer field $(Q,\\square,\\infty_3,\\nabla,\\infty_2)$; then the fields $(Q\\setminus\\{\\infty_3\\},\\nabla,\\infty_2,\\Delta,\\infty)$, $(Q\\setminus\\{\\infty_3,\\infty_2\\},\\Delta,\\infty,+,0)$ and $(Q\\setminus\\{\\infty_3,\\infty_2,\\infty\\},+,0,\\cdot,1)$, relativized as before.",
 axioms: [
  "The field axioms for each of the four structures",
  "Totalization at every level, as for triple fields: each excluded element absorbs under all later operations",
  "Finiteness, in the sense of the double-field entry"
 ],
 theorems: [
  "The three inner structures form a triple field, so by [[tf]] they live on exactly four elements and the outer field has five: $Q\\cong GF(5)$ as a field.",
  "The nonzero elements of $GF(5)$ form the cyclic group $C_4$ under its multiplication $\\nabla$, which must be the additive group of the four-element middle field $GF(4)$; but the additive group of $GF(4)$ is $C_2\\times C_2$, in which every element has order at most $2$, while $C_4$ has an element of order $4$. Contradiction: no quadruple field exists.",
  "The same bookkeeping explains the whole chain. In $k$ nested fields the sizes are $q,q-1,\\dots,q-k+1$, and from the second level on each size must be a prime (a cyclic group that is also elementary abelian has prime order). Two consecutive primes exist only as $2,3$, so beyond double fields the only chain is $4\\supset3\\supset2$: double fields exist in every size $2^m$ with $2^m-1$ prime (and $3$), one triple field exists, and nothing longer.",
  "Every WFF is a theorem: an inconsistent theory proves everything, and its class of models is empty."
 ],
 comments: [
  "The natural limit of this kind of complexity: after [[fi]] (one field), [[df]] (two nested fields) and [[tf]] (three), the fourth step cannot be taken. This is a limit set by arithmetic, not by convention: the sizes of finite fields are prime powers and the orders of their multiplicative groups are one less, and those two sequences allow a chain of three but not four.",
  "A thick arrow (new symbol and axioms) whose target is empty: the only red box in the tree. Compare the sedenions, the doubling of [[oo]], which exist but acquire zero divisors, and [[tf]], which exists but is unique."
 ],
 modelcomments: [
  "None. The theory has no models; its family tree is empty."
 ],
 lean: {
  code: "/-- A quadruple field: a double field whose inner field carries a triple field. -/\nstructure QuadrupleField (Q : Type*) [Field Q] where\n  outer : DoubleField Q\n  inner : @TripleField {x : Q // x ≠ 0} outer.inner\n\n/-- No finite field carries a quadruple field structure. -/\nproof_wanted QuadrupleField.isEmpty (Q : Type*) [Field Q] [Finite Q] : IsEmpty (QuadrupleField Q)",
  notes: [
   "Not in Mathlib. Defined in `MathTree/QuadrupleField.lean` on top of the triple-field structure; the nonexistence is recorded as a `proof_wanted` statement (type-checked, not proved). The proof in the atlas needs two Mathlib facts, `ZMod.card` with the cyclicity of the units of a finite field (`instIsCyclicUnitsOfFinite`) and the structure of the additive group of `GaloisField 2 2`, together with the size bound for triple fields, which is itself only stated.",
   "The Lean side mirrors the nesting of the definitions: `DoubleField D` has a field `inner : Field {x : D // x ≠ 0}`, `TripleField` nests a `DoubleField` on that subtype, and `QuadrupleField` nests a `TripleField`."
  ],
  diff: "Same definition; nothing is proved on either side yet."
 }
},
vs: {
 featured: ["f:vs:r3", "f:vs:rx"],
 name: "Vector Spaces",
 summary: "A vector space is a module whose scalars form a field: an abelian group of vectors with a scalar multiplication by field elements.",
 symbols: "None new; the vector sort, $\\oplus$, $\\mathbf 0$ and $\\lambda v$ come from modules.",
 definitions: "$-v$; linear combination; span; linear independence; basis; dimension; subspace; linear map $T(\\lambda u\\oplus\\mu v)=\\lambda T(u)\\oplus\\mu T(v)$; linear functional and dual space $V^*$. \"Dimension $n$\" is first-order.",
 axioms: [
  "The scalar ring is a field: commutative, $0\\ne1$, and every nonzero scalar has an inverse (the module parent allows any ring; nontriviality and inverses alone would give a division ring)."
 ],
 theorems: [
  "$\\lambda v=\\mathbf0\\imp\\bo{\\lambda=0\\lor v=\\mathbf0}$: scalars cancel, because they are invertible; this is what fails for modules ($2\\cdot1=0$ in $\\Z/2$ over $\\Z$).",
  "Steinitz exchange: a linearly independent set is no larger than a spanning set; hence all bases have the same size (the dimension).",
  "Every vector space has a basis (Zorn's lemma; for finite-dimensional spaces, by extending an independent set), and $\\dim V=n$ forces $V\\cong F^n$.",
  "Rank–nullity: $\\dim\\ker T+\\dim\\mathrm{im}\\,T=\\dim V$ for linear $T:V\\to W$; $\\dim(U+W)+\\dim(U\\cap W)=\\dim U+\\dim W$ for subspaces $U,W$ (as an equation of cardinals; the subtraction form $\\dim(U+W)=\\dim U+\\dim W-\\dim(U\\cap W)$ needs finite dimensions).",
  "A linear map is determined by its values on a basis, and any assignment of values on a basis extends to one.",
  "Every subspace has a complement: $V=U\\oplus W$ for some $W$.",
  "An injective linear map has a left inverse."
 ],
 comments: [
  "One parent, [[modu]]: the scalars are required to form a field. Drawn in the purple branch although its axioms are pure algebra, because the vector spaces one meets are $\\R^n$, $\\C^n$ and function spaces, continua; the branch convention colors by the typical models, and the spaces over finite fields (the $GF(2)^n$ of coding theory, the $GF(q)^n$ of finite geometry) are the exception the convention accepts. From here the purple branch runs up through norms, inner products and completeness to Hilbert spaces, and through $n$-tuples to $\\R^n$ and $\\C^n$.",
  "Theorems: $0v=\\mathbf0$, $\\lambda\\mathbf0=\\mathbf0$, $(-1)v=-v$."
 ],
 modelcomments: [
  "Isomorphism type is the dimension: two spaces over the same field are isomorphic iff their bases have the same cardinality. Every space has a basis; for infinite dimension this is equivalent to Choice (Blass 1984).",
  "For a fixed field, all infinite-dimensional spaces are elementarily equivalent; for finite fields the theory is decidable."
 ],
 lean: {
  code: "class Module (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] extends DistribMulAction R M where\n  add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x\n  zero_smul : ∀ x : M, (0 : R) • x = 0",
  notes: [
   "There is no `VectorSpace` class: a vector space is `Module K V` with `[Field K] [AddCommGroup V]`, the two parents of this box appearing as the two instance arguments, and `•` (the class `SMul`) as the new symbol. `DistribMulAction` carries `λ • (u + v) = λ • u + λ • v`, `(λ * μ) • v = λ • (μ • v)` and `1 • v = v`; `Module` adds the other distributive law and `zero_smul`. Over a ring `zero_smul` and `smul_zero` are redundant, and the constructor `Module.ofMinimalAxioms` omits them, in the spirit of this atlas.",
   "Bases and dimension: `Basis ι K V` (a linear equivalence with the finitely supported functions `ι →₀ K`); existence `Module.Basis.ofVectorSpace` (by Zorn, `Mathlib/LinearAlgebra/Basis/VectorSpace.lean`); all bases have the same cardinality, `Module.Basis.mk_eq_rank`; `Module.rank K V` is a cardinal and `Module.finrank K V` a natural number (`0` in infinite dimension), with `FiniteDimensional K V`. Rank--nullity `LinearMap.finrank_range_add_finrank_ker`; `Submodule.finrank_sup_add_finrank_inf_eq`; a linear map is determined by its values on a basis (`Module.Basis.ext`) and built from them (`Module.Basis.constr`); `Module.Basis.equivFun : V ≃ₗ[K] (ι → K)`.",
   "Instances: `Fin n → K`, `K[X]`, function spaces `α → K`, every field over itself (`Semiring.toModule`) and over its subfields."
  ],
  diff: "Mathlib has no vector-space class: `Module K V` with `[Field K]` is the box, so the atlas's one added axiom (the scalars form a field) is an instance argument in Mathlib rather than a class of its own."
 }
},
gr: {
 featured: ["f:gr:fx", "m:s3", "f:gr:a5"],
 name: "Groups",
 summary: "A group is a monoid in which every element is invertible.",
 symbols: "None; $a^{-1}$ is defined.",
 definitions: "**Notation.** The axiom below is stated in the monoid notation; from then on the standard group notation is used: $ab:=a\\circ b$ (the operation symbol is omitted), and $e$ is often written $1$. $a^{-1}$: the unique $b$ with $ba=e$; $a^{-n}:=(a^{-1})^n$. Order of an element; subgroup; normal subgroup and quotient $G/H$; homomorphism; cyclic; simple; the symmetric group of all permutations of a set.",
 axioms: [
  "$(\\forall a)(\\exists b)\\bo{b\\circ a=e}$ (a left inverse)"
 ],
 theorems: [
  "A left inverse is a right inverse: $ba=e\\imp ab=e$.",
  "Inverses are unique: $ba=e\\land ca=e\\imp b=c$, which is what licenses the symbol $a^{-1}$.",
  "Inversion is an involution, $(a^{-1})^{-1}=a$, hence injective: $b^{-1}=c^{-1}\\imp b=c$; also $(ab)^{-1}=b^{-1}a^{-1}$.",
  "Cancellation: $ab=ac\\imp b=c$.",
  "The equation $ax=b$ has the unique solution $x=a^{-1}b$.",
  "Lagrange: the order of a subgroup divides the order of the group; $a^{|G|}=e$ for finite $G$.",
  "Cayley: every group embeds in the symmetric group on its own elements.",
  "Kernels are exactly the normal subgroups, and $G/\\ker\\varphi\\cong\\mathrm{im}\\,\\varphi$.",
  "Sylow: if the order of a finite group is $p^km$ with $p$ prime and $m$ not divisible by $p$, the group has a subgroup of order $p^k$, and all such subgroups are conjugate.",
  "Cauchy: if a prime $p$ divides $|G|$ then $G$ has an element of order $p$.",
  "A group of prime order is cyclic.",
  "Schur--Zassenhaus: a normal subgroup whose order is coprime to its index has a complement.",
  "Jordan–Hölder: any two composition series of a group have the same length and the same simple factors up to order."
 ],
 comments: [
  "The first-order theory is undecidable (Tarski 1949) and the word problem for finitely presented groups is undecidable (Novikov 1955, Boone 1958), though decidable for free, hyperbolic and automatic groups.",
  "The two-sided form $ab=e\\land ba=e$ is the textbook axiom; one side suffices, and the other is the first theorem."
 ],
 modelcomments: [
  "The finite simple groups are classified (1983, completed 2004): cyclic of prime order, alternating $A_n$ for $n\\ge5$, sixteen families of Lie type, twenty-six sporadic groups.",
  "Specializing all the way down to a single finite group, say the dodecahedron group $A_5$, adds the whole multiplication table as axioms; nothing consistent can be added after that."
 ],
 lean: {
  code: "class Group (G : Type u) extends DivInvMonoid G where\n  inv_mul_cancel : ∀ a : G, a⁻¹ * a = 1",
  notes: [
   "Exactly the minimal axiom of this entry: a monoid with an inverse symbol and only the left-inverse law; the right inverse `mul_inv_cancel` is the first theorem, as here. `DivInvMonoid` supplies `⁻¹`, division with `a / b = a * b⁻¹`, and integer powers `zpow`, all as data with defaults. `CommGroup` adds `mul_comm`; `AddGroup` and `AddCommGroup` are the `to_additive` twins. The textbook two-sided axiom is available as the constructor `Group.ofLeftAxioms`/`Group.ofRightAxioms`.",
   "Theorems (`Mathlib/Algebra/Group/Basic.lean` onward): `inv_inv`, `mul_inv_rev`, `mul_left_cancel`, `inv_eq_of_mul_eq_one_left` (uniqueness), `inv_injective`; Lagrange `Subgroup.card_subgroup_dvd_card`; Cayley `MulAction.toPermHom` with `MulAction.toPerm_injective` (into `Equiv.Perm G`); normal subgroups `Subgroup.Normal`, quotients `G ⧸ N`, first isomorphism theorem `QuotientGroup.quotientKerEquivRange`; Sylow `Sylow.exists_subgroup_card_pow_prime` and the type `Sylow p G` on which `G` acts transitively by conjugation (`Sylow.isPretransitive_of_finite`... via `MulAction.IsPretransitive`).",
   "Instances: `Equiv.Perm (Fin n)` (the symmetric group), `alternatingGroup (Fin n)`, `Multiplicative (ZMod n)` (cyclic), `QuaternionGroup n`, `DihedralGroup n`, `FreeGroup α`, `Matrix.GeneralLinearGroup`, `Matrix.SpecialLinearGroup`, `unitary`."
  ],
  diff: "Identical, including the one-sided inverse axiom; Mathlib inserts `DivInvMonoid` (inverse and division as data with defaults) between `Monoid` and `Group`, so the symbol $a^{-1}$ exists one step before the axiom that pins it down, whereas this entry defines it after the axiom."
 }
},
ag: {
 featured: ["f:ag:z", "m:c3", "f:ag:q"],
 name: "Abelian Groups",
 summary: "An abelian group is a group whose operation is commutative; it is conventionally written additively.",
 symbols: "None; the operation is usually renamed $+$, $0$, $-a$.",
 definitions: "$na$ for $n\\in\\Z$; torsion element ($na=0$ for some $n>0$); rank; direct sum $A\\oplus B$; free abelian group. Every abelian group is a $\\Z$-module.",
 axioms: [
  "$ab=ba$"
 ],
 theorems: [
  "Every subgroup is normal, so every quotient exists; $(ab)^n=a^nb^n$.",
  "Finitely generated abelian groups are direct sums of cyclic groups $\\Z^r\\oplus\\Z/d_1\\oplus\\dots\\oplus\\Z/d_k$ with $d_1\\mid d_2\\mid\\dots\\mid d_k$, uniquely.",
  "A subgroup of a free abelian group is free abelian.",
  "$\\Z/m\\oplus\\Z/n\\cong\\Z/mn$ iff $\\gcd(m,n)=1$ (Chinese remainder theorem).",
  "The torsion elements form a subgroup, and the quotient by it is torsion-free.",
  "A finite abelian group is a direct sum of cyclic groups of prime-power order.",
  "A finitely generated torsion-free abelian group is free."
 ],
 comments: [
  "Two parents: [[gr]] (add commutativity) and [[cmon]] (add inverses). The two routes commute: an abelian group is at once a commutative group and a commutative monoid with inverses, and the Grothendieck group of a cancellative commutative monoid is the way from the second parent to a model of this box.",
  "The first-order theory is **decidable** (Szmielew 1955), in sharp contrast to [[gr]]. One added axiom moves the box across the decidability line.",
  "The vector sort of a [[vs]] is an abelian group, and so is the additive part of every [[ri]]."
 ],
 modelcomments: [
  "Finitely generated abelian groups are classified: $\\Z^r\\oplus\\Z/n_1\\oplus\\dots\\oplus\\Z/n_k$. Subgroups of free abelian groups are free."
 ],
 lean: {
  code: "class CommGroup (G : Type u) extends Group G, CommMonoid G\nclass AddCommGroup (G : Type u) extends AddGroup G, AddCommMonoid G",
  notes: [
   "The additive form `AddCommGroup` is the one mathlib uses everywhere (modules, rings, Lie algebras); the two forms are linked by the type synonyms `Multiplicative` and `Additive` and by `to_additive`. Every subgroup is normal, `Subgroup.normal_of_comm`; every abelian group is a `ℤ`-module, `AddCommGroup.toIntModule`, so the theory of modules applies.",
   "Structure theorem: `AddCommGroup.equiv_free_prod_directSum_zmod` (a finitely generated abelian group is `ℤ^n × ⨁ ZMod (p_i ^ e_i)`), in `Mathlib/GroupTheory/FiniteAbelian/Basic.lean`, and `AddCommGroup.equiv_directSum_zmod_of_finite` for finite groups; subgroups of free abelian groups are free, `Submodule.basisOfPid` over `ℤ`; the torsion subgroup `AddCommGroup.torsion`; the Chinese remainder theorem `ZMod.chineseRemainder`.",
   "Instances: `ℤ`, `ZMod n`, `ℚ`, `AddCircle` (the circle `ℝ ⧸ ℤ`), `Fin n → ℤ`, `FreeAbelianGroup α`."
  ],
  diff: "Identical; Mathlib works mostly with the additive form `AddCommGroup` and generates the multiplicative one by `to_additive`, while the atlas writes the multiplicative form in juxtaposition."
 }
},
zz: {
 featured: ["m:Z", "f:zz:ns"],
 name: "Integer Arithmetic",
 summary: "Integer arithmetic is the theory of the integers $\\Z=\\{\\dots,-2,-1,0,1,2,\\dots\\}$: informally, the natural numbers extended by the negative numbers, so that subtraction always works. Formally it is the theory of a discretely ordered commutative ring with induction. Its standard model $\\Z$ is obtained from $\\N$ by a construction: an integer is represented by a pair of naturals $( a,b)$ standing for $a-b$; two pairs represent the same integer, written $( a,b)\\sim( c,d)$ (read: are equivalent), exactly when $a+d=b+c$, which is $a-b=c-d$ written without subtraction; and $\\Z$ is the set of equivalence classes, \"pairs modulo $\\sim$\", meaning that equivalent pairs are treated as one integer. Equivalently $\\Z$ is characterized as the _initial ring_: the ring that has exactly one homomorphism into every ring (the one sending $1\\mapsto1$).",
 symbols: "None as a construction. As a specialization of rings: a binary predicate $<$.",
 definitions: "$\\Z:=(\\omega\\times\\omega)/{\\sim}$, the set of equivalence classes of pairs, with $[a,b]$ the class of $( a,b)$ (the integer $a-b$). $[a,b]+[c,d]:=[a+c,b+d]$, $[a,b]\\cdot[c,d]:=[ac+bd,ad+bc]$, $-[a,b]:=[b,a]$, $[a,b]<[c,d]:=a+d<b+c$; $\\N\\hookrightarrow\\Z$ by $n\\mapsto[n,0]$. Abbreviations: for a natural number $a$, the integer written $a$ is the class $[a,0]$ (the class containing $( a,0)$) and the integer written $-a$ is the class $[0,a]$ (containing $(0,a)$); every class is of one of these two forms, since $[a,b]=[a-b,0]$ if $a\\ge b$ and $[0,b-a]$ otherwise, and $-[a,b]=[b,a]$ agrees with this. Divisibility, primes, gcd.",
 axioms: [
  "As a construction: none; the ring axioms become theorems.",
  "As a specialization of rings: $a\\cdot b=b\\cdot a$; $<$ is a strict linear order compatible with $+$ and with multiplication by positive elements; no $a$ with $0<a<1$; and induction $\\bo{A(0)\\land(\\forall a)\\bo{\\bo{0\\le a\\land A(a)}\\imp A(a+1)}}\\imp(\\forall a)\\bo{0\\le a\\imp A(a)}$."
 ],
 theorems: [
  "$\\Z$ is an integral domain.",
  "The ring axioms and the order axioms hold for the classes $[a,b]$, and the embedding $n\\mapsto[n,0]$ is a homomorphism of ordered semirings.",
  "Division with remainder: for $b\\ne0$ there are unique $q,r$ with $a=qb+r$, $0\\le r<|b|$; hence every ideal is $n\\Z$ (principal) and $\\gcd$ exists with Bézout's identity $\\gcd(a,b)=ax+by$.",
  "Euclid's lemma $p\\mid ab\\imp\\bo{p\\mid a\\lor p\\mid b}$ and unique factorization into primes.",
  "$\\Z$ is the initial ring: exactly one homomorphism $\\Z\\to R$ into any ring."
 ],
 comments: [
  "Three parents: [[nn]] supplies the pairs, [[sets]] the quotient by $\\sim$, and [[ind]] the specialization to the initial ring: $\\Z$ has exactly one homomorphism into every ring, and it is an integral domain ($ab=0$ forces $a=0$ or $b=0$), so the specialization arrow leaves from [[ind]] rather than from [[ri]]; the integral domain axioms are among the theorems of this box. With induction the axioms are bi-interpretable with Peano arithmetic, so the two presentations agree.",
  "The axiom system is incomplete and undecidable, like [[nn]]: the complete theory $\\mathrm{Th}(\\Z,+,\\cdot)$ of the standard model is undecidable, so no effective axiom system captures it, and every effective one has nonstandard models. Hilbert's tenth problem is unsolvable (Davis, Putnam, Robinson, Matiyasevich 1970). Decidable fragments: $(\\Z,+,<)$ (Presburger 1929) and $(\\Z,\\cdot)$.",
  "$\\Z$ is a Euclidean domain, hence has unique factorization; its field of fractions is [[qq]]."
 ],
 modelcomments: [
  "Nonstandard models exist, as for $\\N$; second-order induction is categorical."
 ],
 lean: {
  code: "inductive Int : Type where\n  | ofNat   : Nat → Int         -- 0, 1, 2, ...\n  | negSucc : Nat → Int         -- -1, -2, -3, ...   (negSucc n = -(n+1))\ninstance : CommRing ℤ := ...      -- Int.instCommRing\ninstance : LinearOrder ℤ := ...\n-- the equivalence-class construction of this entry is not Mathlib's definition but is available as a theorem:\n-- Int is the Grothendieck group of ℕ:  Nat.toInt? / the localization  ℤ ≃+ Localization ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted bodies, and a question mark marks a name not verified against Mathlib.",
   "Mathlib does not construct `ℤ` as pairs of naturals modulo an equivalence, the route of this entry; Lean's core defines it as an inductive type with two constructors (non-negative and negative numbers), so that every integer has a unique representation and arithmetic computes. The ring, order and `IsDomain` instances are then proved by case analysis. The characterization of this entry's second axiom list, a discretely ordered commutative ring with induction, is present as the theorems `Int.induction_on` and the instances `LinearOrderedCommRing ℤ`, `Int.instCharZero`.",
   "Key theorems: `Int.ediv_emod_unique`, `Int.emod_lt_of_pos` (division with remainder, Euclidean domain instance `Int.euclideanDomain`), `Int.gcd_eq_gcd_ab` (Bézout), `Int.Prime.dvd_mul`, unique factorization through `Int.euclideanDomain` and `EuclideanDomain.instIsPrincipalIdealRing`, initiality `Int.castRingHom` with `eq_intCast`."
  ],
  diff: "The construction differs (two constructors instead of a quotient of `ℕ × ℕ`), and this matters for computation but not for mathematics: the two are isomorphic as ordered rings, and the atlas notes that a model has many presentations. Lean again has the standard model with induction over all predicates, not the first-order theory with its nonstandard models."
 }
},
qq: {
 featured: ["m:Q"],
 name: "Prime Fields of Characteristic 0",
 summary: "The theory of the prime field of characteristic zero. The _characteristic_ of a field is the number of times $1$ must be added to itself to give $0$, or $0$ if that never happens; the _prime field_ is the smallest subfield, the one generated by $1$ alone, so called because it has no proper subfield, as a prime has no proper factor. In characteristic $0$ it is the field of quotients of two integers. Its model is the rational numbers $\\Q$, constructed as pairs of integers $( a,b)$, $b\\ne0$, modulo $( a,b)\\sim( c,d)\\iff ad=bc$.",
 symbols: "None as a construction; as a specialization of ordered fields, none.",
 definitions: "$\\Q:=\\big(\\Z\\times(\\Z\\setminus\\{0\\})\\big)/{\\sim}$, with classes written $a/b$. $a/b+c/d:=(ad+bc)/bd$, $(a/b)(c/d):=ac/bd$, $a/b<c/d:=ad<bc$ for $b,d>0$; $\\Z\\hookrightarrow\\Q$ by $a\\mapsto a/1$.",
 axioms: [
  "As a construction: none; the ordered field axioms become theorems.",
  "As a specialization of ordered fields: minimality, every element is a quotient of two integers (not first-order); characteristic $0$ is then a theorem, since every ordered field has characteristic $0$."
 ],
 theorems: [
  "$\\Q$ is a field, the field of fractions of $\\Z$, and the embedding $a\\mapsto a/1$ is a ring homomorphism.",
  "The order is dense (between any two rationals lies a third) and Archimedean (for $x>0$ some $n\\cdot1$ exceeds $x$), so $\\Q$ has no least positive element.",
  "$\\Q$ is countable, and it embeds in every field of characteristic $0$ (the prime field).",
  "$\\sqrt2\\notin\\Q$.",
  "More generally a rational root of a monic integer polynomial is an integer (rational root theorem)."
 ],
 comments: [
  "The first-order theory of $(\\Q,+,\\cdot)$ is undecidable (J. Robinson 1949): $\\Z$ is definable, even by a universal formula (Koenigsmann 2016). Whether the existential theory (Hilbert's tenth problem over $\\Q$) is decidable is open.",
  "Not complete as an ordered field: $\\{x:x^2<2\\}$ has no least upper bound. Filling such gaps is the construction of [[rr]].",
  "$\\Q$ is the field of fractions of [[zz]] and the smallest field of characteristic $0$."
 ],
 modelcomments: [
  "Countable; $(\\Q,<)$ is the unique countable dense linear order without endpoints (Cantor), with a complete decidable theory."
 ],
 lean: {
  code: "structure Rat where\n  num : ℤ\n  den : ℕ\n  den_nz : den ≠ 0\n  reduced : num.natAbs.Coprime den\ninstance : Field ℚ := ...\ninstance : LinearOrderedField ℚ := ...\n-- the field of fractions in general:  FractionRing ℤ ≃+* ℚ  (IsFractionRing.algEquiv)",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted instance bodies, and `LinearOrderedField` is the former bundled class, now the conjunction `[Field ℚ] [LinearOrder ℚ] [IsStrictOrderedRing ℚ]` ([[of]]).",
   "Again a canonical representative instead of an equivalence class: a rational is a pair with positive denominator in lowest terms, so equality is decidable and `ℚ` computes. That this is the field of fractions of `ℤ` in the sense of this entry is the instance `IsFractionRing ℤ ℚ`, and the general construction of this entry's definition (pairs modulo $ad=bc$) is `Localization` / `FractionRing R` for any integral domain, with `FractionRing ℤ ≃ ℚ`. The prime-field property is `Rat.castHom` into any field of characteristic zero, injective by `Rat.cast_injective`.",
   "Theorems: density and the Archimedean property as instances `DenselyOrdered ℚ`, `Archimedean ℚ`; countability `Denumerable ℚ`; irrationality of `√2` as `irrational_sqrt_two`; the rational root theorem `num_dvd_of_is_root`, `den_dvd_of_is_root`."
  ],
  diff: "Mathlib has the model, not the theory: the characterization of this entry (minimal ordered field of characteristic zero) is a set of theorems about `ℚ`, not a class. The construction is by canonical form rather than by quotient, isomorphic as before. The notion of characteristic is `CharZero` and `CharP`, and \"prime field\" as a subfield generated by `1` is `Subfield.closure ∅`? (the bottom subfield, `⊥ : Subfield K`), which Mathlib proves is the image of `ℚ` or of `ZMod p`."
 }
},
rr: {
 featured: ["m:R", "f:rr:hr"],
 name: "Complete Ordered Fields",
 summary: "The theory of ordered fields in which every bounded set has a least upper bound. Its model, unique up to isomorphism, is the real numbers $\\R$, constructed as the Dedekind cuts of $\\Q$ (or, equivalently, as classes of Cauchy sequences).",
 symbols: "None as a construction. As a specialization of ordered fields: set variables for the completeness axiom.",
 definitions: "A cut is a nonempty proper downward-closed subset $\\alpha\\subseteq\\Q$ without greatest element; $\\R$ is the set of cuts. $\\alpha<\\beta:=\\alpha\\subsetneq\\beta$; $\\alpha+\\beta:=\\{p+q:p\\in\\alpha,q\\in\\beta\\}$; products by cases on sign; $\\Q\\hookrightarrow\\R$ by $q\\mapsto\\{p:p<q\\}$. Then $|x|$, intervals, $\\sup$, limits, continuity, derivatives, integrals.",
 axioms: [
  "As a construction: none; the axioms below become theorems.",
  "As a specialization of ordered fields: every nonempty set of reals with an upper bound has a least upper bound (second-order)."
 ],
 theorems: [
  "Archimedean: $\\N$ is unbounded in $\\R$; $\\Q$ is dense in $\\R$.",
  "Every Cauchy sequence converges.",
  "Nested closed intervals have a common point.",
  "Every bounded sequence has a convergent subsequence (Bolzano–Weierstrass).",
  "Intermediate value theorem.",
  "Every positive real has a positive $n$-th root; $\\sqrt2\\in\\R$.",
  "$\\R$ is uncountable (Cantor), and any two complete ordered fields are isomorphic by a unique isomorphism.",
  "Every polynomial of odd degree has a real root, and $\\R$ is real closed: $\\R[i]$ is algebraically closed."
 ],
 comments: [
  "The first-order theory of $(\\R,+,\\cdot,<)$ is the theory of real closed fields: complete, decidable, with quantifier elimination (Tarski 1948). So $\\R$ is elementarily equivalent to the real algebraic numbers and has nonstandard models (the hyperreals). The first-order shadow of completeness: positive elements have square roots and odd-degree polynomials have roots."
 ],
 modelcomments: [
  "Categorical: any two complete ordered fields are isomorphic (Dedekind 1872, Hilbert 1900), so the two parents describe one structure. This is the second-order twin of Dedekind's categoricity for [[nn]].",
  "Alternative construction: equivalence classes of Cauchy sequences of rationals (Cantor 1872); same structure. $\\R$ is the unique ordered field that is both Archimedean and complete."
 ],
 lean: {
  code: "-- construction: Cauchy sequences of rationals modulo null sequences\nstructure Real where ofCauchy ::\n  cauchy : CauSeq.Completion.Cauchy (abs : ℚ → ℚ)\n-- characterization: a complete ordered field is a conjunction of instances (no bundled class any more),\n--   [Field R] [ConditionallyCompleteLinearOrder R] [IsStrictOrderedRing R]\n-- and any two are isomorphic as ordered rings (Mathlib/Algebra/Order/CompleteField.lean):\ndef ConditionallyCompleteLinearOrderedField.inducedOrderRingIso (R S : Type*)\n    [Field R] [ConditionallyCompleteLinearOrder R] [IsStrictOrderedRing R]\n    [Field S] [ConditionallyCompleteLinearOrder S] [IsStrictOrderedRing S] : R ≃+*o S",
  notes: [
   "Both sides of this entry are in Mathlib. The construction is by Cauchy sequences (`CauSeq.Completion.Cauchy`), not by Dedekind cuts; the atlas records both as presentations of the same model. The characterization is a `Field` with a `ConditionallyCompleteLinearOrder` and `IsStrictOrderedRing` (the former class `ConditionallyCompleteLinearOrderedField` was unbundled; its name survives as a namespace), an ordered field in which every nonempty bounded set has a supremum (`ConditionallyCompleteLinearOrder`: `sSup`, `sInf` as data with the least-upper-bound axioms), and the uniqueness theorem of this entry is `ConditionallyCompleteLinearOrderedField.inducedOrderRingIso` together with `Real.instConditionallyCompleteLinearOrder` (`Mathlib/Algebra/Order/CompleteField.lean`).",
   "Key theorems: `Real.instArchimedean`, `Rat.denseRange_cast`, `Real.exists_isLUB`, `cauchySeq_tendsto_of_complete`, Bolzano–Weierstrass `tendsto_subseq_of_bounded`, the intermediate value theorem `intermediate_value_Icc`, roots `Real.sqrt` and `Real.rpow`, uncountability `Cardinal.mk_real` (`= 𝔠`), odd-degree polynomials have a root (no named theorem in Mathlib) and `Complex.isAlgClosed` for the closure."
  ],
  diff: "The construction differs (Cauchy sequences, chosen because it works for any absolute value and any field) but the characterization matches the atlas exactly: this is one of the two categorical boxes of the tree that Mathlib also states as a theory with a uniqueness theorem. Mathlib phrases completeness with `sSup` as data (a function returning a junk value on unbounded sets) rather than with a second-order axiom quantifying over subsets; the difference is again data-with-defaults."
 }
},
cc: {
 featured: ["m:C", "f:cc:qbar"],
 name: "Algebraically Closed Fields",
 summary: "The theory of algebraically closed fields of characteristic zero and continuum cardinality. Its model, unique up to isomorphism, is the complex numbers $\\C$: pairs of reals with the product $( a,b)( c,d)=( ac-bd,\\ ad+bc)$.",
 symbols: "None; $i:=(0,1)$ is defined.",
 definitions: "$\\C:=\\R\\times\\R$ with componentwise addition and the product above; $i^2=-1$; write $a+bi$ for $( a,b)$. Conjugate $\\overline{a+bi}:=a-bi$; modulus $|z|:=\\sqrt{z\\bar z}$; $z^{-1}=\\bar z/|z|^2$ for $z\\ne0$; $\\R\\hookrightarrow\\C$ by $a\\mapsto a+0i$.",
 axioms: [
  "As a construction: none; the field axioms become theorems.",
  "As a specialization of fields: characteristic $0$; algebraically closed (for each $n\\ge1$, every monic polynomial of degree $n$ has a root); cardinality $2^{\\aleph_0}$ (not first-order)."
 ],
 theorems: [
  "Every polynomial of degree $n$ splits into $n$ linear factors.",
  "The only algebraic extension of $\\C$ is $\\C$ itself.",
  "$\\C\\cong\\R[x]/(x^2+1)$, $[\\C:\\R]=2$; $|zw|=|z|\\,|w|$, $\\overline{zw}=\\bar z\\,\\bar w$, and $z\\bar z=|z|^2$.",
  "Euler: $e^{i\\theta}=\\cos\\theta+i\\sin\\theta$.",
  "Every $z\\ne0$ is $re^{i\\theta}$ and has exactly $n$ $n$-th roots.",
  "$\\C$ admits no field order ($i^2=-1<0$ would contradict $x^2\\ge0$); its automorphism group as a field is huge, but only the identity and conjugation are continuous.",
  "Algebraically closed fields of characteristic $0$ are elementarily equivalent (Tarski).",
  "Quantifier elimination gives decidability."
 ],
 comments: [
  "Fundamental theorem of algebra: $\\C$ is algebraically closed (d'Alembert 1746, Gauss 1799, Argand 1806), and $[\\C:\\R]=2$.",
  "Alternative constructions: $\\C\\cong\\R[x]/(x^2+1)$, or the algebraic closure of $\\R$.",
  "$\\C$ cannot be ordered ($i^2=-1<0$ contradicts the order axioms): the branch trades order for algebraic closure.",
  "Two continuous automorphisms (identity and conjugation) but, with Choice, $2^{2^{\\aleph_0}}$ discontinuous ones; $\\R$ has exactly one."
 ],
 modelcomments: [
  "Characteristic $0$ and algebraic closure give the complete decidable theory $\\mathrm{ACF}_0$ (Tarski, A. Robinson), so $\\C$ is elementarily equivalent to the algebraic numbers; algebraically closed fields of equal characteristic and equal uncountable cardinality are isomorphic (Steinitz 1910), which is why the cardinality axiom pins $\\C$ down."
 ],
 lean: {
  code: "structure Complex where\n  re : ℝ\n  im : ℝ\ninstance : Field ℂ := ...\ninstance : IsAlgClosed ℂ := Complex.isAlgClosed      -- the fundamental theorem of algebra\ninstance : CharZero ℂ := ...\ntheorem Cardinal.mk_complex : #ℂ = 𝔠",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted instance bodies.",
   "The construction is this entry's: pairs of reals with the product `(a, b) * (c, d) = (ac - bd, ad + bc)`. The characterization is spread over three declarations: the field instance, the mixin `IsAlgClosed ℂ` proved via Liouville's theorem (`Complex.exists_root`, `Mathlib/Analysis/Complex/Polynomial/Basic.lean`), and `CharZero ℂ`; the cardinality condition is a theorem, `Cardinal.mk_complex`, since Mathlib has no class \"of cardinality 𝔠\". Uniqueness of the algebraic closure of a given field is `IsAlgClosure.equiv`; that two algebraically closed fields of characteristic 0 and the same uncountable cardinality are isomorphic (Steinitz) is not in Mathlib.",
   "Theorems: `Polynomial.splits_iff_card_roots`? (`IsAlgClosed.splits`), `Complex.norm_mul`, `Complex.exp_mul_I` (Euler), `IsAlgClosed.exists_pow_nat_eq` ($n$-th roots), `Complex.ext_iff`, `Complex.conj_conj`, the non-orderability as the absence of a `LinearOrderedField ℂ` instance (provable: `Complex.not_lt_zero_iff`? there is a partial order `Complex.partialOrder` on ℂ, not a field order), `Complex.finrank_real_complex : finrank ℝ ℂ = 2`."
  ],
  diff: "Same construction, and the axioms of this entry become one class (`Field`), two mixins (`IsAlgClosed`, `CharZero`) and one theorem (cardinality); Mathlib's `IsAlgClosed` is the class the atlas calls the box, minus the cardinality clause it cannot express as a class. Tarski's decidability of the theory is not formalized."
 }
},
hh: {
 featured: ["m:H"],
 name: "4D Real Division Algebras",
 summary: "The theory of four-dimensional division algebras over $\\R$. By Frobenius' theorem its model, unique up to isomorphism, is the quaternions $\\Hq$: pairs of complex numbers with the Cayley–Dickson product $( a,b)( c,d)=( ac-\\bar db,\\ da+b\\bar c)$.",
 symbols: "None.",
 definitions: "$\\Hq:=\\C\\times\\C$ with componentwise addition, the product above and conjugate $\\overline{( a,b)}:=(\\bar a,-b)$. Norm $N(q):=q\\bar q$; $q^{-1}=\\bar q/N(q)$. Unit quaternions $\\{q:N(q)=1\\}$; pure quaternions (real part zero).",
 axioms: [
  "As a construction: none; the division ring axioms become theorems.",
  "As a specialization of division rings: the center is $\\R$ and the dimension over the center is $4$."
 ],
 theorems: [
  "$N(pq)=N(p)N(q)$ (Euler's four-square identity); $\\overline{pq}=\\bar q\\,\\bar p$.",
  "$N(q)=0\\imp q=0$, so $\\Hq$ is a division ring.",
  "$i^2=j^2=k^2=ijk=-1$ and $ij=-ji$: multiplication is not commutative; the center is $\\R$.",
  "Every quaternion satisfies a real quadratic $q^2-2\\,\\mathrm{Re}(q)\\,q+N(q)=0$.",
  "$\\Hq$ is algebraic over $\\R$ of degree $\\le2$ elementwise.",
  "Frobenius (1878): $\\R$, $\\C$, $\\Hq$ are the only finite-dimensional associative real division algebras.",
  "Unit quaternions form the group $SU(2)\\cong S^3$.",
  "$q\\mapsto(v\\mapsto qvq^{-1})$ is the double cover $SU(2)\\to SO(3)$."
 ],
 comments: [
  "Alternative description: quadruples $t+xi+yj+zk$ of reals with $i^2=j^2=k^2=ijk=-1$; then $N(q)=t^2+x^2+y^2+z^2$ and the pure quaternions are $\\R^3$.",
  "$\\Hq$ is definable inside the real field (as $\\R^4$ with a polynomial product), so its first-order theory is decidable, like that of [[rr]]."
 ],
 modelcomments: [
  "Frobenius (1878): $\\R$, $\\C$, $\\Hq$ are the only finite-dimensional associative division algebras over $\\R$, so the specialization determines $\\Hq$. Multiplication is not commutative: the field axiom fails while the division ring axioms hold.",
  "The unit quaternions form the Lie group $SU(2)$ (a red box in the family tree of [[lg]]), the 3-sphere, and conjugation on pure quaternions gives the double cover $SU(2)\\to SO(3)$; spin-$\\tfrac12$ lives here."
 ],
 lean: {
  code: "-- Quaternion algebras over any commutative ring, with parameters:\nstructure QuaternionAlgebra (R : Type*) (a b : R) where\n  re : R\n  imI : R\n  imJ : R\n  imK : R\n-- notation ℍ[R, a, b];  the quaternions are  ℍ[R] := ℍ[R, -1, -1]\ninstance : DivisionRing ℍ[ℝ] := ...        -- Mathlib/Analysis/Quaternion.lean, with the norm\ninstance : Algebra ℝ ℍ[ℝ] := ...",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for omitted instance bodies.",
   "Mathlib defines quaternion algebras `ℍ[R, a, b]` over any commutative ring `R` with $i^2 = a$, $j^2 = b$ (`Mathlib/Algebra/Quaternion.lean`), and the Hamilton quaternions as the case `a = b = -1` over `ℝ`; the division ring and normed algebra instances, `Quaternion.normSq`, conjugation `star`, and the identity `map_mul Quaternion.normSq` (this entry's four-square identity) are proved. The doubling construction of this entry (pairs of complex numbers) is not Mathlib's definition but `Quaternion.equivProd`/`QuaternionAlgebra.equivTuple` give the coordinates.",
   "Missing: Frobenius's theorem (this entry's characterization, the reason for the box's name) is not in Mathlib; the unit quaternions as `SU(2)` and the double cover of `SO(3)` are not yet there either, though `Matrix.specialUnitaryGroup` exists."
  ],
  diff: "Mathlib has the model, generalized (any base ring, any pair of parameters), but not the theory: the atlas's box is \"the 4-dimensional real division algebras\", a class with one model by Frobenius, and that theorem is absent. Mathlib's construction is by four coordinates rather than by Cayley–Dickson doubling of `ℂ`; isomorphic, as always."
 }
},
oo: {
 featured: ["m:O"],
 name: "8D Normed Division Algebras",
 summary: "The theory of eight-dimensional normed division algebras over $\\R$. By Hurwitz's theorem its model, unique up to isomorphism, is the octonions $\\Oc$: pairs of quaternions with the Cayley–Dickson product, no longer associative. The branch ends here.",
 symbols: "None.",
 definitions: "$\\Oc:=\\Hq\\times\\Hq$ with componentwise addition, the product above and conjugate $(\\bar a,-b)$; norm $N(x):=x\\bar x$; inverse $\\bar x/N(x)$.",
 axioms: [
  "As a construction: none.",
  "As a specialization of vector spaces: $F=\\R$, dimension $8$, with a bilinear product having a unit, a positive definite multiplicative norm $N(xy)=N(x)N(y)$, and alternativity $x(xy)=(xx)y$, $(yx)x=y(xx)$."
 ],
 theorems: [
  "$N(xy)=N(x)N(y)$ (Degen's eight-square identity).",
  "$N(x)=0\\imp x=0$, so every nonzero octonion is invertible.",
  "Not associative but alternative: $x(xy)=(xx)y$ and $(yx)x=y(xx)$.",
  "Any two octonions generate an associative subalgebra (Artin), and the Moufang identities hold.",
  "Hurwitz (1898): $\\R,\\C,\\Hq,\\Oc$ are the only normed real division algebras, of dimensions $1,2,4,8$.",
  "Doubling once more (sedenions) creates zero divisors.",
  "The automorphism group of $\\Oc$ is the exceptional Lie group $G_2$, of dimension 14."
 ],
 comments: [
  "Alternative description: basis $1,e_1,\\dots,e_7$ with $e_i^2=-1$ and a multiplication table encoded by the Fano plane.",
  "The automorphism group of $\\Oc$ is the exceptional Lie group $G_2$ ([[la]]); the octonions underlie $F_4,E_6,E_7,E_8$."
 ],
 modelcomments: [
  "**The end of the branch.** Cayley–Dickson doubling gives $\\R\\to\\C\\to\\Hq\\to\\Oc\\to\\mathbb S$; each step loses a property: order, commutativity, associativity, and finally division (the sedenions $\\mathbb S$ have zero divisors). Hurwitz (1898): normed division algebras exist only in dimensions $1,2,4,8$; Bott–Milnor and Kervaire (1958): real division algebras of any kind exist only in those dimensions.",
  "The unit and norm conditions alone force dimension $1,2,4$ or $8$ and determine $\\Oc$ in dimension $8$ (Hurwitz)."
 ],
 lean: {
  code: "-- Not in Mathlib: no Octonion type, no Cayley–Dickson construction, no Hurwitz theorem.\n-- A faithful definition would double the quaternions:\nstructure Octonion where\n  a : ℍ[ℝ]\n  b : ℍ[ℝ]\n-- with  (a, b) * (c, d) := (a * c - star d * b, d * a + b * star c)\n-- and would prove:  normSq_mul, alternativity, and  IsEmpty (NormedDivisionAlgebra of dimension 16)",
  notes: [
   "The octonions are absent from Mathlib, together with the Cayley–Dickson construction that would produce them from the quaternions, the eight-square identity, alternativity and Hurwitz's theorem. Non-associative algebras are expressible (`NonUnitalNonAssocRing`, `Module`, `IsScalarTower`), so nothing prevents the definition; the atlas's entry is a specification of what would be proved.",
   "Related material that exists: `NonUnitalNonAssocSemiring`, `Matrix` Lie algebras, `LieAlgebra` (a different non-associative structure), `QuaternionAlgebra` one level down, and the exceptional groups only as abstract Dynkin diagrams (`CartanMatrix.G₂`)."
  ],
  diff: "The box has no counterpart at all: neither the theory (8-dimensional normed division algebras) nor the model. It is the clearest example in the comparison of a piece of mathematics that is standard, finite, and elementary yet unformalized, chiefly because nothing in Mathlib's analysis or geometry has needed it yet."
 }
},
fn: {
 featured: ["m:prime7", "m:times6", "m:maj2"],
 name: "Functions",
 summary: "A set (or several sets) with typed functions $f\\colon S_{i_1}\\times\\dots\\times S_{i_k}\\to S_j$ and no axioms: first-order logic with equality plus function symbols. Every operation in the tree is a function of this kind, a relation is the special case with values in $\\{0,1\\}$, a constant is a function of no arguments; this is the raw material from which the algebraic and relational branches are cut.",
 symbols: "Function symbols $f,g,\\dots$, each with a list of input sorts and an output sort; a $k$-ary symbol is written $f(x_1,\\dots,x_k)$, a binary one infix, a nullary one as a constant $c$.",
 definitions: "Arity. Total (defined on every tuple; all functions here are total). Composition $g\\circ f$ where the types match; identity; projections $\\pi_i(x_1,\\dots,x_k)=x_i$. Injective, surjective, bijective; inverse. Image and preimage. Graph of $f$: the relation $\\{(x,y):f(x)=y\\}$. Currying: a function of two arguments as a function returning a function (needs [[sets]]). Term: an expression built from variables and function symbols; the clone of a set of functions: everything obtainable from them by composition, projections and substitution. One unary function $S\\to S$: a monounary algebra; one binary $S\\times S\\to S$: a magma.",
 axioms: [
  "None beyond the equality axioms: a function symbol is declared with its arity and sorts, which already says that it assigns one output to each tuple of inputs. Single-valuedness cannot even be stated, let alone fail: $f(x)$ is a _term_, the grammar produces exactly one term per input tuple, and the congruence rule ($x=y$ implies $f(x)=f(y)$) is what makes its value well defined. It becomes an axiom only in the relational paraphrase: trading $f$ for its graph, a $(k{+}1)$-ary relation $R_f$, requires $\\forall\\bar x\\,\\exists! y\\,R_f(\\bar x,y)$ --- which is how set theory, having only $\\in$, handles functions."
 ],
 theorems: [
  "Functions and relations are interdefinable: a function is a relation that is total and single-valued, $(\\forall x)(\\exists!\\,y)R(x,y)$, and a relation is a function with values in $\\{0,1\\}$; the graph of a $k$-ary function is a $(k+1)$-ary relation.",
  "Composition is associative and the identity is neutral, so the functions $S\\to S$ form a monoid under composition (the transformation monoid of $S$, [[mon]]) and the bijections a group ([[gr]]); every monoid embeds in a transformation monoid and every group in a permutation group (Cayley).",
  "Counting: there are $n^{n^k}$ functions $S^k\\to S$ on an $n$-element set; one unary function up to isomorphism: $1,3,7,19,47,130,343,951,\\dots$ (OEIS A001372, the monounary algebras); one binary function: $1,10,3330,178\\,981\\,952,\\dots$ (A001329, the magmas).",
  "A function $S\\to S$ on a finite set is injective iff surjective iff bijective (pigeonhole); on an infinite set these come apart, and a set is infinite iff some injection $S\\to S$ is not onto (Dedekind).",
  "The term functions of a presentation form a clone (closed under composition and containing the projections); two sets of functions on the same carrier generate the same clone iff each is expressible by terms in the other, which is the equivalence of presentations behind [[struct]]."
 ],
 comments: [
  "One parent, [[lpce]]: function symbols of arbitrary arity and sorts are added. The two children specialize the signature: [[mg]] keeps a single binary function $S\\times S\\to S$, [[rel]] keeps the $\\{0,1\\}$-valued functions. All operations of the algebraic branch are functions in this sense, and the real functions $\\R\\to\\R$ of [[rf]] are the analyst's special case.",
  "Several carrier sets are allowed (a vector space with its scalar field is two sorts), so a function may take arguments from different sets. In this generality a set with functions is what Tegmark's definition of a mathematical structure takes as its data ([[pres]]); the functions they generate are the structure ([[struct]]).",
  "Set theory ([[sets]]) encodes a function as its graph, a set of ordered pairs; here, below set theory, a function symbol is primitive, as in first-order logic, and no set of pairs is needed.",
  "**Computable functions.** A function on a set whose elements are coded as strings is _computable_ when some program computes it. This project fixes MLISP, the nine-symbol language of the MLISP page, as the defining language, and the choice costs nothing: MLISP-computable equals partial recursive, proved in the Lean library (`MathTree/MLISPTuring.lean`: `turing_complete` encodes every partial recursive function, and the fueled-evaluator theorem gives the converse). The halting problem limits deciding, not defining: no algorithm tells whether a given program halts, so membership in the class is proved program by program, as the library does for every program of this atlas, but the class itself is exact."
 ],
 modelcomments: [
  "Models: any set with any functions. Tabulated: primality on $\\{1,\\dots,7\\}$ (a unary $\\{0,1\\}$-valued function, a property), multiplication on $\\{0,\\dots,5\\}$ (a binary function whose values leave the set, two sorts) and majority on $\\{0,1\\}$ (a ternary function). Others: $\\N$ with successor, a permutation of a finite set, $\\Z$ with addition, scalar multiplication $K\\times V\\to V$; every model of every box of the algebraic branch is one."
 ],
 lean: {
  code: "structure FirstOrder.Language where\n  Functions : ℕ → Type u   -- function symbols, by arity\n  Relations : ℕ → Type v   -- relation symbols, by arity\nclass FirstOrder.Language.Structure (L : Language) (M : Type w) where\n  funMap : ∀ {n}, L.Functions n → (Fin n → M) → M\n  RelMap : ∀ {n}, L.Relations n → (Fin n → M) → Prop",
  notes: [
   "A first-order language `FirstOrder.Language` lists its function symbols by arity, `L.Functions n`, and a structure `L.Structure M` interprets each by `funMap` as an honest function `(Fin n → M) → M`; this box is a language with function symbols only (single-sorted in Mathlib). Functions themselves are primitive in Lean (`α → β`): composition `Function.comp` with `Function.comp_assoc`, the monoid of self-maps `Function.End`, the graph `Function.graph`, currying `Function.curry` and `Function.uncurry`, counting `Fintype.card_fun`.",
   "Cayley's theorem is `MulAction.toPermHom`; pigeonhole for self-maps of a finite type is `Finite.injective_iff_surjective`; the counts up to isomorphism and the clone of a structure are not in Mathlib."
  ],
  diff: "Mathlib's languages are single-sorted and carry relation symbols alongside function symbols; this box keeps several sorts (as the vector-space and module boxes need) and leaves relation symbols to its child [[rel]]."
 }
},
rel: {
 featured: ["f:rel:nle", "f:rel:betw"],
 name: "Relations",
 summary: "A set (or several sets) with typed relations $R\\subseteq S_{i_1}\\times\\dots\\times S_{i_k}$, equivalently functions with values in $\\{0,1\\}$, and no axioms: the $\\{0,1\\}$-valued case of [[fn]]. One binary relation is a digraph, the first theory of the relational branch; reflexivity, symmetry, transitivity and the rest of that branch are axioms added on top.",
 symbols: "Relation symbols $R,E,\\le,\\sim,\\dots$, each with a list of input sorts; $R(a_1,\\dots,a_k)$ holds or fails.",
 definitions: "An $n$-ary relation on $X$ is $R\\subseteq X^n$, or its characteristic function $\\chi_R\\colon X^n\\to\\{0,1\\}$. Unary relations are properties (subsets); binary ones are read as arrows or as comparisons. Reflexive, irreflexive, symmetric, antisymmetric, transitive, total (any two comparable); equivalence relation, preorder, partial order, linear order, well-order. Converse $R^{-1}$, composition $R;S$, reflexive and transitive closures. Function: a relation with $(\\forall a)(\\exists!\\,b)R(a,b)$. Betweenness: a ternary relation. A $k$-ary relation on $n$ points is one of $2^{n^k}$.",
 axioms: [
  "None beyond the equality axioms: a relation symbol is declared with its arity and sorts."
 ],
 theorems: [
  "Equivalence relations on $X$ correspond exactly to partitions of $X$.",
  "Composition of relations is associative, with equality as identity, so the binary relations on $X$ form a monoid with converse; Tarski's calculus of binary relations is undecidable and not finitely axiomatizable as an equational theory (Monk).",
  "A function is a bijection iff it has a two-sided inverse, and then the inverse is unique.",
  "Every partial order extends to a linear order (Szpilrajn); a finite one by topological sorting.",
  "A linear order is a well-order iff it admits no infinite descending chain (using dependent choice); well-founded induction: if $A$ holds of $x$ whenever it holds of all $R$-predecessors of $x$, then $A$ holds everywhere, for well-founded $R$.",
  "Counting: $2^{n^k}$ $k$-ary relations on $n$ labeled points; one binary relation up to isomorphism: $2,10,104,3044,291\\,968,\\dots$ (OEIS A000595), the digraphs with loops allowed."
 ],
 comments: [
  "Parent [[fn]]: a relation is a function whose values are truth values, which is how Tegmark's definition of a structure treats relations. Child [[dg]]: a single binary relation, from which the whole relational branch grows by adding axioms. Within set theory ([[sets]]) a relation is a subset of a cartesian product, and a set with relations and functions is a presentation ([[pres]]).",
  "Well-orders are the backbone of set theory: ordinals, and \"every set can be well-ordered\" is equivalent to Choice (Zermelo).",
  "Relations of arity three and more are rare in the tree but not in mathematics: betweenness in geometry, the ternary relation $x+y=z$ that encodes addition when no function symbol is allowed, the satisfaction relation $\\mathfrak M\\models\\varphi$ of [[mod]]."
 ],
 modelcomments: [
  "Models: any set with relations of any arity; the family tree shows orders, an equivalence relation, divisibility, a graph and a ternary betweenness relation."
 ],
 lean: {
  code: "def Rel (α : Type u) (β : Type v) := α → β → Prop\nstructure Setoid (α : Sort u) where\n  r : α → α → Prop\n  iseqv : Equivalence r\ndef Function.Injective (f : α → β) : Prop := ∀ ⦃a₁ a₂⦄, f a₁ = f a₂ → a₁ = a₂\nclass IsWellOrder (α : Type u) (r : α → α → Prop) extends IsTrichotomous α r, IsTrans α r, IsWellFounded α r : Prop",
  notes: [
   "Relations come in two forms: `Rel α β` is the bare function type `α → β → Prop`, and `SetRel α β` the set of pairs, with composition `SetRel.comp` and converse `SetRel.inv`; the properties of this entry are the `Prop`-classes `Std.Refl`, `Std.Symm`, `IsTrans`, `Std.Antisymm`, `Std.Trichotomous`, `IsWellFounded` in `Mathlib/Order/RelClasses.lean`. Equivalence relations are `Setoid` and their quotients `Quotient s`, so this entry's `x/∼` is a type former with `Quotient.mk`, `Quotient.lift` and `Quotient.sound`. Functions are primitive (λ-terms), not relations with a uniqueness condition; `Function.Injective`, `Surjective`, `Bijective` and `Equiv α β` (bundled bijections with inverse) are the notions used.",
   "Theorems: `Setoid.classes` for the partition correspondence, `Function.bijective_iff_has_inverse`, `WellFounded.induction` for well-founded induction, and `extend_partialOrder` for Szpilrajn (`Mathlib/Order/Extension/Linear.lean`)."
  ],
  diff: "Two representational choices differ: relations are predicates rather than sets of pairs (so `R(a,b)` is a proposition, not a membership statement), and functions are primitive rather than functional relations (so `f a` is an application, and the graph is `Function.graph`). Nothing mathematical changes, but this entry's definition arrow from `Sets` becomes, in Lean, a definition arrow from the core type theory."
 }
},
lang: {
 concept: true,
 featured: [],
 name: "Formal Languages",
 summary: "A formal language is a set of strings over an alphabet, given by formation rules that say which strings are well formed. Two kinds of language feed the tree: (1) _logical languages_, whose well-formed strings are read as propositions, containing for example symbols for functions, relations and quantifiers; (2) _programming languages_, whose well-formed strings are read as programs and as data: for MLISP, the programs are the strings over its nine symbols that leave one value on the stack, and the data are the strings over `0` and `c` that do the same. Adding axioms and rules of inference to a logical language gives a formal system ([[fs]]), while adding computational rules to a programming language lets it define presentations ([[pres]]). A formal language fixes what can be said, not what is correct: it has no axioms, theorems or meaning.",
 symbols: "",
 definitions: "Alphabet; string; formation rules (a grammar), and the language as the set of well-formed strings. For a logical language the formation rules are the typing rules of its signature (defined in [[fs]]): a string is well formed when every symbol receives inputs of its input sorts; term; formula; sentence (a formula with no free variables). For a programming language: program, and value (a string read as data); MLISP's rule, \"leaves one value on the stack\", is the same typing rule for a one-sorted signature. Translation between languages: a map of symbols to strings (terms and formulas, or programs) that preserves sorts.",
 axioms: [],
 theorems: [
  "The same formal language serves many formal systems (the language of groups carries the group axioms, the monoid axioms, or no axioms at all) and the same theory can be written in different languages (groups with $(\\cdot,{}^{-1},e)$ or with the single operation $ab^{-1}$); the language is a choice of vocabulary, not of content.",
  "A language with a countable alphabet has countably many strings, so a theory in it is countable and, by Löwenheim–Skolem, has models of every infinite size as soon as it has one; and a programming language over a finite alphabet has countably many programs, so only countably many functions are ever definable.",
  "The well-formed formulas of propositional and first-order logic and the well-formed strings of MLISP are context-free languages (checking them needs a counter for matching brackets or stack depth and nothing more), while the set of theorems of a formal system is in general only recursively enumerable: well-formedness is cheap, truth is not.",
  "The arrows of the tree that add symbols enlarge the language, those that add axioms keep it; a language of function symbols only is that of [[fn]], of $\\{0,1\\}$-valued symbols only that of [[rel]]."
 ],
 comments: [
  "The root of the foundation: a formal system ([[fs]]) is a logical language with axioms and rules of inference, and a presentation ([[pres]]) is a set with functions written as programs in a programming language. The logic boxes [[pc]], [[lpc]] and [[lpce]] are formal systems whose language is the logic itself; MLISP (Section on MLISP) is the programming language of this atlas.",
  "The word is used in the computer-science sense of a formal language, any set of well-formed strings (Chomsky); logicians often say \"language\" for the list of symbols alone, which this atlas calls the signature and defines under [[fs]]."
 ],
 lean: {
  code: "structure FirstOrder.Language where\n  Functions : ℕ → Type u\n  Relations : ℕ → Type v\ninductive FirstOrder.Language.Term (L : Language) (α : Type u') : Type _\ninductive FirstOrder.Language.BoundedFormula (L : Language) (α : Type u') : ℕ → Type _\nabbrev FirstOrder.Language.Sentence (L : Language) := L.Formula Empty",
  notes: [
   "`FirstOrder.Language` is a signature (symbols by arity, single-sorted); terms, bounded formulas and sentences are the inductive types above, and `FirstOrder.Language.LHom` is a translation of signatures. The logic is fixed: first-order with equality."
  ],
  diff: "Mathlib has no separate object for the choice of logic; it is first-order logic with equality throughout."
 }
},
th: {
 concept: true,
 featured: [],
 name: "Theories",
 summary: "Mathematical theories are equivalence classes of formal systems, two formal systems being equivalent when each proves the other's axioms, after a translation of symbols if their vocabularies differ. When the two systems have the same symbols and the same deduction rules, this is all there is to check: once each system proves the other's axioms it proves all of the other's theorems, since a theorem is derived from the axioms by the shared rules, so the two systems have exactly the same theorems. When the vocabularies differ, each system's symbols are first defined in terms of the other's (a translation), each system must prove the translations of the other's axioms, and the two translations must undo each other: translating a formula there and back must give a formula that is provably equivalent to the original (_up to provable equivalence_: the string need not come back identical, only an equivalence between the two must be provable). Without this last clause the relation is mutual interpretability, which is weaker (ZF and ZFC are mutually interpretable through Gödel's constructible universe but are different theories). Every box of this tree is a theory in this sense; concretely a theory is a deductively closed set of sentences, the theorems $\\mathrm{Th}(F)$ of any formal system $F$ in the class.",
 symbols: "",
 definitions: "$\\mathrm{Th}(F)=\\{\\varphi: F\\vdash\\varphi\\}$; $F\\sim G$ iff $\\mathrm{Th}(F)=\\mathrm{Th}(G)$ in the same language, or iff a translation carries theorems onto theorems in both directions. Consistent (no $\\varphi$ with both $\\varphi$ and $\\neg\\varphi$ provable); complete (every sentence or its negation); decidable; effectively axiomatizable (a decidable axiom set); finitely axiomatizable. Definitional extension; definitional equivalence (interpretations in both directions, inverse up to provable equivalence).",
 axioms: [],
 theorems: [
  "Adding a theorem as an axiom changes the formal system and not the theory; changing the alphabet needs a translation, not string equality: the propositional calculi with $\\{\\neg,\\lor\\}$ and with the Sheffer stroke present the same theory.",
  "The theory of an effective formal system is recursively enumerable, but not every theory is of this kind: the true sentences of arithmetic form a complete consistent theory that no effective formal system presents (Gödel, Tarski).",
  "A theory need not describe one structure: the theory of groups has $C_2$ and $C_3$ among its models, and a first-order theory with an infinite model has models of every infinite size (Löwenheim–Skolem); categoricity is the exception.",
  "Completeness for first-order logic: $T\\vdash\\varphi$ iff $\\varphi$ holds in every model of $T$ (Gödel), so a first-order theory is determined by its models; this fails for second-order logic with standard semantics."
 ],
 comments: [
  "Obtained from [[fs]] by collecting theorems and identifying systems with the same theorems: a quotient, and the step that turns a syntactic object into the thing the tree is made of. The trunk of the tree continues from here to [[pc]], the first particular theory, and a theory joined with a structure that satisfies it is a model ([[mod]]).",
  "The tree draws effective theories, those presented by a formal system with decidable axioms and rules; the concept is wider (any deductively closed set), which matters for [[nn]], whose true theory is not effective."
 ],
 lean: {
  code: "def FirstOrder.Language.Theory (L : Language) := Set L.Sentence\ndef Theory.IsSatisfiable (T : L.Theory) : Prop := Nonempty (ModelType T)\ndef Theory.IsComplete (T : L.Theory) : Prop :=\n  T.IsSatisfiable ∧ ∀ φ : L.Sentence, T ⊨ φ ∨ T ⊨ φ.not   -- ⊨ carries a superscript b in Mathlib",
  notes: [
   "A `FirstOrder.Language.Theory` is any set of sentences; Mathlib works semantically, with `T ⊨ φ` (`Theory.ModelsBoundedFormula`, written with a superscript b in Mathlib) in place of provability and compactness `Theory.isSatisfiable_iff_isFinitelySatisfiable` as its main tool, so the closure of this entry becomes the set of semantic consequences, which agrees with it by completeness. `Theory.IsComplete`, `Theory.IsSatisfiable`, and Vaught's test `Cardinal.Categorical.isComplete`."
  ],
  diff: "Mathlib does not identify a theory with its closed set; it keeps the axiom set and compares theories by their models."
 }
},
pres: {
 concept: true,
 nobranch: true,
 nomodels: true,
 featured: [],
 name: "Presentations",
 summary: "A presentation is a collection of sets and functions: carrier sets $S_1,\\dots,S_n$ together with chosen functions $f_a\\colon S_{i_1}\\times\\dots\\times S_{i_k}\\to S_j$ between them, relations included as $\\{0,1\\}$-valued functions. A presentation of a signature ([[fs]]) assigns a set to each sort and a function of the stated type to each symbol; it is the signature interpreted in actual sets, that is, a model of [[fn]] with that signature: the concrete object, sets with functions defined by lookup tables or computations, before any axioms are asked of it and before different descriptions of the same thing are identified.",
 symbols: "",
 tableau: {title: "Presentation tableaus", parts: ["We specify a presentation by its _presentation tableau_, showing the cardinality of each set followed by definitions of each of its functions by lookup tables (where colors indicate which sets input and output variables belong to) or by computations.",
  {t: "c5eq"},
  "This tableau specifies the group $C_5$ (integers modulo 5) with equality. So there are sets $\\{0,1,2,3,4\\}$ and $\\{0,1\\}$ (interpretable as $\\{\\mathrm{False},\\mathrm{True}\\}$). The four functions can be interpreted as multiplication (a bivariate function), inverse (a univariate function), identity (a constant function of zero variables) and equality (a Boolean function of two group elements that specifies whether they are equal); the tables are ordered from the largest arity to the smallest. We use red for a set that can be interpreted as Boolean.",
  "When a set is infinite, its lookup tables never end, so the presentation tableau is written _computationally_ instead: the set is specified by rules that create its elements as strings, and each function by a program in the language of the MLISP page that computes it on those strings. Here are the natural numbers with $0$, successor, addition and multiplication, that is, a presentation of the standard model of Peano arithmetic ([[nn]]):",
  {c: "N"},
  "Above the rule: the set $S_1$ is countably infinite, the string `0` is one of its elements, and whenever a string $i$ is an element so is `0ic` (the pair of $0$ and $i$, which plays the role of $i+1$); so the elements are the nested pairs $0$, $\\{0,0\\}$, $\\{0,\\{0,0\\}\\}$, \u2026, the number $n$ being $n$ pairs deep. Below the rule: one row per function, with its type and the program that computes it; `iib0jcfjd` is addition, read as: if $i$ is a pair, add its second part to the pair of $0$ and $j$, else return $j$; i.e. $(i+1)+j = i+(j+1)$ and $0+j=j$. The same four programs run on the MLISP page, and every tableau of a countable model in the atlas is of this kind. A finite tableau is the same thing drawn as grids:",
  "The tables are a human-friendly way of writing programs in the language of the MLISP page: a lookup table is a list, and a list $[x,y,z]$ is the nested pair $\\{x,\\{y,\\{z,0\\}\\}\\}$, written `xyz0ccc`. A binary table is the list of its rows, so the multiplication table of $C_3$ is the program `B0120ccc1200ccc2010ccc0ccc#`, and with the appliers `uiibjbfjad#` (`iUu` is entry $i$ of the list `U`) and `ojikuu#` (`ijBo` is entry $j$ of row $i$ of `B`) the product $i\\circ j$ is `ijBo`, in the same reverse Polish spirit as every other symbol; a unary table is a list `U` applied as `iUu`, and a constant is simply its value. So every finite tableau is a set of programs, exactly like the tableaus of the countable structures, and the pictures are the same programs drawn as grids."]},
 definitions: "$P=\\langle(S_i)_{i\\in I};(f_a)_{a\\in A}\\rangle$ with finitely many sets (the interpreted sorts) and generator functions, the sets possibly infinite. Reduct: forget some generating functions. Finite presentation: finite carriers and tabulated functions, encodable as a finite string of integers (number of sets, their sizes, then for each function its arity, its argument and output sorts and its value table). Encoding length: the number of bits of the string, a measure of the complexity of the presentation.",
 axioms: [],
 theorems: [
  "A model of a mathematical theory consists of a presentation and a dictionary describing which set of the presentation each sort of the theory stands for and which function of the presentation, possibly a composition of listed ones, each symbol of the theory stands for, such that every axiom of the theory holds under this reading ([[mod]]). The same presentation can be a model of several theories through different dictionaries: a group presentation is a model of [[gr]], of [[mon]] by forgetting the inverse, and of [[mg]] by forgetting everything but the product.",
  "A presentation satisfies a theory or not: $(\\{0,1\\},0,+\\bmod2)$ satisfies the group axioms, $(\\N,0,+)$ does not; the same presentation can satisfy a theory and the theories of its reducts (a group presentation is a monoid presentation after forgetting the inverse).",
  "Finite presentations can be listed by the length of their encoding, which enumerates them all; infinite ones need an algorithm for their functions, and only countably many are computable.",
  "The same structure has many presentations, differing in the choice of generating functions and in their encoding length: the three tables of $C_3$ and the one division table, the eight Boolean connectives and NAND alone. Which presentations present the same structure is the subject of [[struct]].",
  "A theory too, which is why this atlas draws presentations as a box and not an oval, and the easiest kind: fix a signature and impose no axioms at all. The presentations of that signature are exactly the models of this axiomless theory, and every tableau exhibits one explicitly; [[fn]] is the generic case (typed symbols $f\\colon S^{k}\\to S$, no axioms), with [[mg]] (one binary symbol) and monounary algebras as the smallest instances. The class of all presentations across all signatures is not a single theory, since the signature is a parameter --- the same situation as [[clone]], which is a theory for each fixed arity."
 ],
 comments: [
  "Obtained from [[fn]] by choosing the sets and the functions: the models of [[fn]] (and of [[rel]], its $\\{0,1\\}$-valued case) are exactly the presentations, which is what the construction arrow from [[fn]] says. Pairing a presentation with a theory it satisfies gives [[mod]]; identifying presentations that describe the same thing gives [[struct]].",
  "The word presentation is used here as in the Mathematical Universe paper's definition of a mathematical structure (a choice of generating relations), not as the generators-and-relations presentation of a group. In standard model theory a presentation is simply a structure for a fixed signature."
 ],
 modelcomments: [],
 lean: {
  code: "class FirstOrder.Language.Structure (L : Language) (M : Type w) where\n  funMap : ∀ {n}, L.Functions n → (Fin n → M) → M\n  RelMap : ∀ {n}, L.Relations n → (Fin n → M) → Prop",
  notes: [
   "The language MLISP in which the presentations of the countable models are written is formalized in the MathTree library (file `MathTree/MLISP.lean`): its values, a parser for the program strings, a lazy big-step semantics proved deterministic, an executable evaluator proved sound, and theorems that every program shown under a tableau (naturals, integers, rationals) computes what it claims, for all inputs; for instance `prime_iff` states that the primality program returns 1 exactly for Mathlib's `Nat.Prime`.",
   "`L.Structure M` is a presentation with signature `L` and one carrier `M`: `funMap` and `RelMap` are the chosen functions and relations. The dictionary of the first key fact is this instance itself when the theory's symbols are the presentation's own, and a language map `φ : LHom L L'` with `φ.reduct` when the theory's symbols are renamed or a subset of them (a reduct); `M ⊨ T` (`Theory.Model`) then says that every axiom of `T` holds. Mathlib has no dictionary that sends a symbol to a term (a composition of listed functions), which the first key fact allows. `Substructure.closure` is generation of elements, not of functions.",
   "!!The MathTree library (file `MathTree/Clones.lean`, 7 November 2026) adds what Mathlib lacks here: `presentation_models_empty` states the fifth key fact, that every `L.Structure M` is a model of the axiomless theory `($\\varnothing$ : L.Theory)` (Mathlib's `model_empty`); and `generated_iff_term` proves that the term functions `Term.realize` of a structure are exactly the compositional closure `Generated` of its function symbols, which is the dictionary of the first key fact made precise: a symbol of the theory is sent to a term, i.e. to an element of the presentation's clone ([[clone]])."
  ],
  diff: "What this atlas calls a presentation is Mathlib's (and model theory's) structure, the concrete object; what this atlas calls a mathematical structure is its isomorphism type, which Mathlib uses but does not name as an object (the MathTree library does, as `MathStructure`); the identification by mutual generation in [[clone]] has no counterpart in Mathlib (the MathTree library supplies `Generated` and the theory `AbstractClone`)."
 }
},
struct: {
 concept: true,
 nobranch: true,
 featured: [],
 name: "Mathematical Structures",
 summary: "A mathematical structure is a presentation up to isomorphism: the equivalence class of all presentations that differ only in how their elements are named. Relabelling the elements of a group table gives a different-looking table of the same group, and that is the only identification made here, so a structure has the signature of its presentations and satisfies exactly the theories they satisfy; it is what model theory calls an isomorphism type (model theory's own word structure names the concrete object, this atlas's presentation), what the gray model boxes of this atlas denote, and what a theory describes. The coarser identification by mutual generation, which forgets even the choice of generating functions, is the subject of [[clone]].",
 symbols: "",
 tableau: {title: "Isomorphic presentations", parts: ["Two presentations are isomorphic when a one-to-one renaming of the elements of each set turns every table of the one into the corresponding table of the other. The cyclic group $C_4$ with the elements named in the usual order,",
  {t: "c4"},
  "and the same group after swapping the names $2$ and $3$:",
  {t: "c4r"},
  "The second table is the first with every $2$ replaced by $3$ and vice versa, then rows and columns sorted back into the order $0,1,2,3$. The two tableaus are different presentations of one mathematical structure. Keeping the identity first, a group of order $n$ has $(n-1)!/|\\mathrm{Aut}|$ different-looking tables; $C_4$ has three, since only the renaming $1\\leftrightarrow3$ is an automorphism."]},
 definitions: "Isomorphism: presentations $A=(S_1,\\dots,S_n;f_1,\\dots,f_m)$ and $B=(T_1,\\dots,T_n;g_1,\\dots,g_m)$ of the same shape (same number of sets and functions, with $f_a$ and $g_a$ of the same type) are isomorphic when there are bijections $\\sigma_i\\colon S_i\\to T_i$ with $\\sigma_j(f_a(x_1,\\dots,x_k))=g_a(\\sigma_{i_1}(x_1),\\dots,\\sigma_{i_k}(x_k))$ for every $a$ and all arguments; equivalently, $\\sigma$ carries the graph of each $f_a$ onto the graph of $g_a$. Mathematical structure: an isomorphism class of presentations, $[P]_{\\cong}$. A structure is a model of a theory $T$ when its presentations are (one is iff all are, since isomorphism preserves every sentence), so the models of each box of the tree are mathematical structures, counted up to isomorphism. Automorphism: an isomorphism of a presentation with itself; $\\mathrm{Aut}(P)$ is the symmetry group of the structure. Closed mathematical structure: the class of a presentation under mutual generation, i.e. its clone ([[clone]]); every structure lies in one closed structure, and a closed structure contains many structures.",
 axioms: [],
 theorems: [
  "Isomorphism is an equivalence relation on presentations of a given shape, and the finest identification used in this atlas: two presentations on the same sets with the identity as renaming are isomorphic only if they are identical. If the order of the functions is regarded as notation, isomorphism is taken after reordering them; a change of the order of the arguments of a function is not an isomorphism (it is a composition, see [[clone]]).",
  "Counting: the number of models of a theory of order $n$ is the number of its structures of that size, OEIS A000001 for groups ($1,1,1,2,1,2,1,5,\\dots$), A001423 for semigroups up to isomorphism and anti-isomorphism, A001329 for magmas ($1,10,3330,\\dots$); the counts of closed structures ([[clone]]) are smaller.",
  "Every structure determines its automorphism group and its orbits, which are what an inhabitant can observe; isomorphic presentations have conjugate automorphism groups.",
  "Isomorphism types of finite presentations are enumerable: list the presentations by the length of their encoding and keep one per class; an isomorphism between finite presentations is found by trying the bijections, pruned by invariants such as element orders and automorphism counts.",
  "A structure need not determine its clone's other presentations: the three-table presentation of $C_3$ and its division table are not isomorphic (different shapes) and are two structures, while they are one closed structure."
 ],
 comments: [
  "Obtained from [[pres]] by the quotient under isomorphism; the arrow from [[mod]] forgets which theory was satisfied, and the arrow to [[clone]] forgets the choice of generating functions as well. Model theory and Mathlib work with the concrete objects, which they call structures (an interpretation of a fixed signature, this atlas's presentation), and speak of isomorphism types where this atlas says mathematical structure; isomorphism is `FirstOrder.Language.Equiv`.",
  "Until 18 October 2026 this atlas used the coarser identification (mutual generation) under the name mathematical structure, following the Mathematical Universe paper; that notion is now called a closed mathematical structure and lives in [[clone]], because a closed structure can contain presentations that are models of a theory and presentations that are not (a group and its division table), whereas a structure in the present sense satisfies exactly what any of its presentations satisfies.",
  "The signature (the symbols with their input and output sorts, [[fs]]) is part of a structure: presentations with different signatures, such as $C_3$ by three tables and by division alone, are different structures even when they generate each other."
 ],
 modelcomments: [],
 lean: {
  code: "structure FirstOrder.Language.Equiv (M N : Type*) [L.Structure M] [L.Structure N]\n    extends M ≃ N where\n  map_fun' : ∀ {n} (f : L.Functions n) (x), toFun (funMap f x) = funMap f (toFun ∘ x)\n  map_rel' : ∀ {n} (r : L.Relations n) (x), RelMap r (toFun ∘ x) ↔ RelMap r x",
  notes: [
   "`L.Equiv M N` is an isomorphism of presentations of signature `L`: a bijection of the carriers that commutes with every function symbol and preserves every relation symbol; `L.Structure M` itself is a presentation. A mathematical structure in the sense of this entry is the class of `M` under `L.Equiv`, which Mathlib does not form as an object but uses throughout (the `Nonempty (L.Equiv M N)` of categoricity statements).",
   "!!The MathTree library forms it (file `MathTree/Clones.lean`, 7 November 2026): `MathStructure L` is the quotient of the bundled `L`-structures by Mathlib's `equivSetoid`, the relation `Nonempty (M ≃[L] N)`; `MathStructure.of` sends a presentation to its structure and `MathStructure.of_eq_iff` proves that two presentations give the same structure iff they are isomorphic. It is a quotient of the models of [[pres]]'s axiomless theory, not a theory: the only one of the three concept boxes that is not axiomatizable. The fifth key fact is in Lean as `c3_add_mem_division` and `c3_sub_mem_product`: the product and the division of $C_3$ are terms of each other."
  ],
  diff: "Agrees with Mathlib: structures up to isomorphism in a fixed signature; the isomorphism type itself is an object only in the MathTree library (`MathStructure`)."
 }
},
clone: {
 concept: true,
 nobranch: true,
 featured: [],
 name: "Clones",
 summary: "The clone of a presentation is its compositional closure: the set of all functions that can be built by composing its generating functions, plugging variables and earlier results into argument places in any order. Two presentations with the same clone, after a relabelling of their sets, generate each other: each function of one is a composition of functions of the other. A clone can therefore be viewed as an equivalence class: the class of all presentations that generate the same functions. Since every presentation in the class determines the clone, a clone is conveniently specified by a single presentation that generates it, and any other presentation in the class would do as well. We also refer to a clone as a _closed mathematical structure_: it forgets not only the names of the elements, as a mathematical structure does ([[struct]]), but also which functions were chosen as generators.",

 symbols: "",
 tableau: {title: "One clone with two equivalent presentations", parts: ["The cyclic group $C_3$ by product, inverse and identity, and by its division table $a/b$:",
  {t: "c3"},
  {t: "c3div"},
  "Each generates the other: $a/b=a\\circ b^{-1}$ one way, $a^{-1}=(b/b)/a$ and $a\\circ b=a/((b/b)/b)$ the other. The two tableaus have one clone, the nine functions $ax+by$ with $a,b\\in\\{0,1,2\\}$, so they are one closed structure, though two structures in the sense of [[struct]]; and only one of them is a group, since division is neither associative nor commutative and has no identity element. A clone generated by a group is also generated by non-groups.",
  "The same with an infinite set, where the tableaus are computational: the integers with zero, addition and subtraction, and the integers under subtraction alone:",
  {c: "z0pm"},
  {c: "zsub"},
  "Subtraction is listed in the first presentation, and the second recovers the other two functions as $0=x-y$ with $y=x$, i.e. $x-x$, and $x+y=x-((y-y)-y)$; the programs of the second are those of the first for $-$, so the two tableaus share their helper rows. One clone, two equivalent presentations, in a case where neither generating set can be read off from a finite table."]},
 definitions: "Clone of $P$: the smallest set of functions on the sets of $P$ that contains the generators of $P$ and all _projections_ and is closed under composition. The projections are the functions $(x_1,\\dots,x_k)\\mapsto x_i$ that return one of their arguments (the identity for $k=1$; for $k\\ge2$ functions such as $(x,y)\\mapsto x$ that ignore the others); they are what makes the informal \"plug in variables in any order\" precise, since composition alone never reorders, repeats or drops arguments, while $f(y,x)$, $f(x,x)$ and $f(x,g(x,y))$ are compositions of $f$ and $g$ with projections. The clone is thus exactly the set of term functions $t(x_1,\\dots,x_k)$, bare variables included. Its binary part is the set of $n\\times n$ tables reachable from the two projection tables $X_{ij}=i$ and $Y_{ij}=j$ (the functions $(x,y)\\mapsto x$ and $(x,y)\\mapsto y$) by applying the generators entrywise, which is how the projections enter the algorithm: they are the tables one starts from. A listed constant counts as generated when some one-variable term is constant with that value ($e=a/a$). Mutual generation: $P$ and $Q$ generate each other iff their clones coincide after a bijection of corresponding sets (term equivalence; Marczewski's weak isomorphism). Closed mathematical structure: a clone, i.e. the class of all presentations generating it. A closed structure _is a model_ of a theory $T$ when one of the presentations generating it is a model of $T$ (an existential statement, like metrizable or orientable); it _contains_ a model of $T$ when some presentation inside the clone is one, whether or not that presentation generates the clone.",
 axioms: [],
 theorems: [
  "Decidable, with a halting algorithm: to test whether a presentation $P$ generates another presentation $Q$ (whether $Q$'s generators are terms of $P$), close the projection tables under $P$'s generators until nothing new appears (at most $n^{n^k}$ tables of arity $k$ on $n$ points) and look $Q$'s tables up; do the same in the other direction. Deciding term equivalence of finite algebras is EXPTIME-complete (Bergman, Juedes, Slutzki 1999), so the straightforward algorithm is essentially optimal.",
  "Three closures of increasing size: the compositional closure (composition only, this entry), the computational closure (composition with equality tests and branching, and search for infinite sets) and the logical closure (first-order definability). On a finite set the computational closure consists of the functions preserving every isomorphism between substructures (Pixley), and the logical closure of the functions invariant under the automorphism group (Krasner), so at the logical level a finite closed structure is its symmetry group. Which closure is the right one depends on what someone defining functions on the mathematical structure can do: compose measurements, compare outcomes and branch, or survey the whole set at once.",
  "Counts: on two elements the clones generated by functions of arity at most two are Post's 26 classes, 17 up to the swap $0\\leftrightarrow1$; on three elements the 3330 magmas up to isomorphism generate 411 clones, the 24 semigroups 18, and on four elements the 188 semigroups generate 126. Under inclusion the clones on a finite set form a lattice, Post's lattice on two elements.",
  "Coarser than isomorphism, and not only by definable operations: Kearnes and Szendrei (J. Group Theory 2004) construct non-isomorphic finite groups with the same clone; the smallest member of their family has order $260=4\\cdot5\\cdot13$ ($x\\circ y=x\\,y\\,[y,x]^{40}$ turns one into the other and back), and a search finds no such pair of groups of order at most 24. Abelian groups and nilpotent groups of class 2 are term-equivalent only when isomorphic.",
  "Which properties pass between presentations with the same clone: being idempotent, a band, a rectangular band or a semilattice does (every term of such an operation has the property, or the only truly binary term is the operation itself); being a group, a monoid, a semigroup or commutative does not (the division table of any group with more than two elements is the counterexample). On the website the closure identifies the Boolean algebra, NAND and $\\mathrm{GF}(2)$; $C_3$ and its division; $\\mathrm{GF}(3)$ and the double field $D_3$ (both primal); the two double fields $D_8$ and $D_8'$ (both primal); and a preorder with its converse.",
  "Axiomatizable, which is why this atlas draws clones as a box and not an oval: for each arity $n$, the clones of $n$-ary functions are exactly the models of an equational theory, the _Menger algebras_ of rank $n$ --- one sort, a superposition operation $\\mu(f;g_1,\\dots,g_n)$ and projection constants $e_1,\\dots,e_n$, with three equation schemes: superassociativity, $\\mu(e_i;g_1,\\dots,g_n)=g_i$, and $\\mu(f;e_1,\\dots,e_n)=f$. Every abstract model is isomorphic to a clone of actual $n$-ary functions (the Cayley-type representation theorem of Menger and of Dudek and Trokhimenko), rank 1 is exactly [[mon]], and the binary clone parts drawn in the Hasse diagrams below are finite rank-2 models, with the two projection tables as $e_1$ and $e_2$. Capturing all arities in one theory (abstract clones, equivalently Lawvere theories) needs one sort per arity, hence an infinite signature."
 ],
 comments: [
  "Obtained from [[struct]] by the further quotient under mutual generation; clones are ordered by inclusion and form a lattice on each finite set (Post's lattice on two elements). In universal algebra the clone of an algebra is its set of term operations, and algebras with the same clone are called term-equivalent; in model theory the corresponding notions are definitional equivalence and bi-interpretability."
 ],
 modelcomments: [
  "No example boxes are shown here: a presentation of the tree _generates_ a clone rather than being a model of one. The models of the clone theory itself are the Menger algebras of the key facts; the one generated by the Boolean algebra, the Sheffer stroke and $\\mathrm{GF}(2)$ alike is the 16-element algebra of all binary Boolean functions."
 ],
 lean: {
  code: "class MathTree.AbstractClone (C : ℕ → Type u) where\n  proj : ∀ {n : ℕ}, Fin n → C n\n  comp : ∀ {n m : ℕ}, C n → (Fin n → C m) → C m\n  comp_proj : ∀ {n m : ℕ} (i : Fin n) (g : Fin n → C m), comp (proj i) g = g i\n  comp_proj_right : ∀ {n : ℕ} (f : C n), comp f proj = f\n  comp_assoc : ∀ {n m k : ℕ} (f : C n) (g : Fin n → C m) (h : Fin m → C k),\n    comp (comp f g) h = comp f (fun i => comp (g i) h)",
  notes: [
   "!!The equational theory of this box, in the MathTree library (file `MathTree/Clones.lean`, 7 November 2026): `AbstractClone` has one sort `C n` per arity, the projections, superposition and the three laws of the sixth key fact; `MengerAlgebra n` is its one-sorted rank-$n$ part, and every arity of an abstract clone is a Menger algebra. Its models: `Ops α n`, all $n$-ary operations on a set, and `Clone G`, the compositional closure `Generated` of a family of generators (a presentation's operations), both with the laws by `rfl`. `generated_iff_term` identifies `Generated` with Mathlib's term functions `Term.realize`, so the clone of a presentation is its set of term functions in Mathlib's sense. The fifth key fact's identifications are theorems: NAND generates NOT and OR and is generated by them (`not_mem_nand`, `or_mem_nand`, `nand_mem_notOr`), and the product and division of $C_3$ generate each other (`c3_add_mem_division`, `c3_sub_mem_product`), each closed by `decide`.",
   "Mathlib itself has the term functions of a structure (`Term.realize`) but no object for the set of all of them, no closure under composition and no term equivalence; the MLISP closure of the MathTree library computes clones of finite presentations directly. The third closure of the key facts, the logical one, is in Mathlib as `FirstOrder.Language.DefinableFun` (a function whose graph is first-order definable), together with `Definable` sets; the compositional closure of this entry would sit between `Term.realize` and `DefinableFun`."
  ],
  diff: "A notion without a counterpart in Mathlib; the MathTree library supplies the theory (`AbstractClone`, `MengerAlgebra`), the closure (`Generated`) and its identification with Mathlib's term functions."
 }
},
pr: {
 featured: ["f:pr:unif", "f:pr:gauss"],
 name: "Probability Spaces",
 summary: "A probability space is a measure space of total measure one: a set $\\Omega$ of outcomes, a $\\sigma$-algebra of events, and a measure $P$ with $P(\\Omega)=1$. Everything in probability theory is a definition or a theorem about such a space: events are measurable sets, random variables are measurable functions, expectation is the integral, and independence is a product formula.",
 symbols: "None new: the measure $\\mu$ of [[mea]] is renamed $P$.",
 definitions: "Event: a measurable set $A$; $P(A)$ its probability. Random variable: a measurable function $X\\colon\\Omega\\to\\R$; its distribution $P(X\\in B)$: discrete (countably many values), absolutely continuous (with a density), or neither (the Cantor distribution is continuous, without atoms, yet has no density). Expectation $E[X]=\\int X\\,dP$ when $X$ is integrable; variance $E[(X-E X)^2]$ when $E[X^2]<\\infty$. Independence: $P(A\\cap B)=P(A)P(B)$, and for random variables, of all the events they define. Conditional probability $P(A\\mid B)=P(A\\cap B)/P(B)$ for $P(B)>0$. Convergence almost surely, in probability, in distribution. Sample mean $\\bar X_n=\\tfrac1n\\sum X_i$; estimator; the statistical notions are definitions here.",
 axioms: [
  "$P(\\Omega)=1$ (on top of the measure-space axioms)"
 ],
 theorems: [
  "Elementary rules, all from additivity and $P(\\Omega)=1$: $P(A^c)=1-P(A)$, $P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$, $P(A)\\le1$; Bayes: $P(A\\mid B)=P(B\\mid A)P(A)/P(B)$ for $P(A),P(B)>0$.",
  "Linearity of expectation for integrable $X,Y$; $E[XY]=E[X]E[Y]$ for independent integrable $X,Y$, and $\\mathrm{Var}(X+Y)=\\mathrm{Var}X+\\mathrm{Var}Y$ for independent $X,Y$ with finite second moments.",
  "Strong law of large numbers: for independent identically distributed $X_i$ with $E|X_1|<\\infty$, the sample mean converges almost surely to $E[X_1]$ (Kolmogorov; Etemadi's proof needs only pairwise independence).",
  "Central limit theorem: for independent identically distributed $X_i$ with variance $0<\\sigma^2<\\infty$, $\\sqrt n(\\bar X_n-E X_1)/\\sigma$ converges in distribution to the standard Gaussian, whatever the distribution of $X_1$.",
  "Borel--Cantelli: if $\\sum P(A_n)<\\infty$ then almost surely only finitely many $A_n$ occur; Kolmogorov's zero--one law: an event in the tail $\\sigma$-algebra $\\bigcap_n\\sigma(X_n,X_{n+1},\\dots)$ of an independent sequence has probability $0$ or $1$.",
  "Existence of infinite product spaces (Kolmogorov extension): independent sequences with prescribed distributions exist, so the laws above have models."
 ],
 comments: [
  "One parent, [[mea]], and one axiom: this is the smallest step in the tree with the largest audience. Every theorem of measure theory is a theorem here, and the integral of [[mea]] becomes the expectation.",
  "Finite probability (dice, cards, coins) is the case of a finite $\\Omega$ with weights $p_\\omega\\ge0$ summing to $1$, uniform ($p_\\omega=1/|\\Omega|$) for a fair die or coin and arbitrary for a loaded one; no $\\sigma$-algebra is needed and probability is weighted counting ([[fset]]). The measure-theoretic definition is forced by infinite sequences of trials and by continuous distributions.",
  "Statistics is not a separate theory: an estimator is a function of the sample, a confidence interval a measurable set, a hypothesis test a decision rule, and their properties (consistency, unbiasedness, optimality, error probabilities) are theorems of this box; what is not a mathematical question is which probability space describes the data."
 ],
 modelcomments: [
  "Models: a coin ($\\Omega=\\{H,T\\}$, $P=\\tfrac12$ each), a die, the uniform distribution on $[0,1]$ (Lebesgue measure restricted), the Gaussian on $\\R$, the Poisson process on $[0,\\infty)$, infinite coin tossing $\\{0,1\\}^\\N$ with the product measure. Non-models: a measure space of infinite total mass ($\\R$ with Lebesgue measure)."
 ],
 lean: {
  code: "class MeasureTheory.IsProbabilityMeasure (μ : Measure α) : Prop where\n  measure_univ : μ Set.univ = 1\n\ntheorem ProbabilityTheory.strong_law_ae {X : ℕ → Ω → ℝ} (hint : Integrable (X 0))\n    (hindep : Pairwise fun i j => IndepFun (X i) (X j)) (hident : ∀ i, IdentDistrib (X i) (X 0)) :\n    ∀ᵐ ω, Tendsto (fun n => (∑ i ∈ range n, X i ω) / n) atTop (nhds (E[X 0]))  -- E written with a blackboard E in Mathlib",
  notes: [
   "A probability space is a measure space with the class `IsProbabilityMeasure μ` (one axiom, `measure_univ`), exactly this entry; `ProbabilityMeasure α` bundles it. Independence is `IndepFun` and `iIndepFun`, conditional probability `ProbabilityTheory.cond` with Bayes as `cond_eq_inv_mul_cond_mul`, variance `ProbabilityTheory.variance`, the Gaussian `gaussianReal`, finite probability `PMF`.",
   "The strong law is `ProbabilityTheory.strong_law_ae` (in Etemadi's pairwise form); the central limit theorem is not in Mathlib at the time of writing."
  ],
  diff: "Same definition, with the probability measure as a typeclass on a measure rather than a separate structure; the expectation is the Bochner integral `∫ x, X x ∂μ`, written with a blackboard-bold E, `E[X]`."
 }
},
mat: {
 featured: ["f:mat:pauli", "f:mat:rot"],
 name: "Matrices",
 summary: "A matrix is a linear map written in coordinates: once bases are chosen, a linear map $V\\to W$ between spaces of dimensions $n$ and $m$ is an $m\\times n$ array $(T_{ij})$, composition is the row-by-column product, and the maps $V\\to V$ form the algebra $M_n(F)$. Equivalently a matrix is a tensor of type $(1,1)$ in $V\\otimes V^*$; the two parents say the same thing from the two sides.",
 symbols: "The entries $T_{ij}$; the product $(ST)_{ij}=\\sum_k S_{ik}T_{kj}$.",
 definitions: "Transpose; identity, diagonal, triangular, symmetric, orthogonal, unitary, Hermitian matrices. Determinant $\\det$ (the signed volume scaling); trace; rank; inverse ($\\det\\ne0$). Eigenvalue, eigenvector, characteristic polynomial $\\det(T-\\lambda I)$; diagonalizable; Jordan normal form. Similarity $T\\sim STS^{-1}$: the same map in another basis. Row reduction and Gaussian elimination; systems of linear equations $Tx=b$.",
 axioms: [
  "None: a matrix is a linear map of [[lo]] after a choice of bases, or a rank-2 tensor of [[ts]]; the product and the determinant are definitions."
 ],
 theorems: [
  "Change of basis: the matrices of one linear map in two bases are similar, and the determinant, trace, rank, characteristic polynomial and eigenvalues are the same for similar matrices, so they are properties of the map.",
  "$\\det(ST)=\\det S\\det T$, $\\det T^{\\mathsf T}=\\det T$, and $T$ is invertible iff $\\det T\\ne0$ iff $Tx=0$ has only the solution $x=0$ iff rank $n$.",
  "Cayley--Hamilton: every matrix satisfies its own characteristic polynomial, $p_T(T)=0$.",
  "Jordan normal form: over an algebraically closed field every matrix is similar to a block-diagonal matrix of Jordan blocks, unique up to order; over $\\R$ the real Jordan form, and symmetric matrices are orthogonally diagonalizable with real eigenvalues (spectral theorem).",
  "Gaussian elimination solves $Tx=b$ in $O(n^3)$ operations and computes the rank, the determinant and the inverse; the row and column ranks are equal.",
  "$M_n(F)$ is a simple associative algebra of dimension $n^2$, and every finite-dimensional associative algebra embeds in some $M_n(F)$ (the regular representation)."
 ],
 comments: [
  "Two parents: [[lo]] (a linear map in coordinates) and [[ts]] (a tensor with one upper and one lower index). The box is the computational face of linear algebra: everything an operator does, a matrix does with numbers, and the basis-independence theorems say which numbers mean something.",
  "$M_n(F)$ is the universal model of [[aa]], where Cayley--Hamilton and the regular representation were stated before this box existed; they are at home here.",
  "Matrices over finite fields (coding theory) and over $\\Z$ (lattices, integer programming) are models too; the box is purple, like its parents, because the matrices of physics and of numerical computation have real or complex entries."
 ],
 modelcomments: [
  "Models: the identity, a rotation matrix $\\begin{pmatrix}\\cos\\theta&-\\sin\\theta\\\\ \\sin\\theta&\\cos\\theta\\end{pmatrix}$, the Pauli matrices, a Jordan block, the matrix of $d/dx$ on polynomials of degree $\\le n$ (nilpotent), a Markov transition matrix, the $2\\times2$ matrices over $GF(2)$."
 ],
 lean: {
  code: "def Matrix (m n : Type*) (α : Type*) := m → n → α\ndef LinearMap.toMatrix (v₁ : Basis n R M₁) (v₂ : Basis m R M₂) : (M₁ →ₗ[R] M₂) ≃ₗ[R] Matrix m n R\ntheorem Matrix.aeval_self_charpoly (M : Matrix n n R) : aeval M M.charpoly = 0",
  notes: [
   "`Matrix m n α` is a function of two indices; `LinearMap.toMatrix` and `Matrix.toLin` are the two directions of the coordinate correspondence (given bases), with `LinearMap.toMatrix_comp` for the product. Determinant `Matrix.det` with `Matrix.det_mul` and `Matrix.det_transpose`, trace `Matrix.trace`, rank `Matrix.rank` with `Matrix.rank_eq_finrank_range_toLin`, invertibility `Matrix.isUnit_iff_isUnit_det`, the characteristic polynomial `Matrix.charpoly` and Cayley--Hamilton `Matrix.aeval_self_charpoly`; the algebra structure is `Matrix.instAlgebra`.",
   "The Jordan normal form and Gaussian elimination as an algorithm are not in Mathlib in the form stated here (the spectral theorem for self-adjoint operators is, `LinearMap.IsSymmetric.eigenvectorBasis`)."
  ],
  diff: "Same objects; Mathlib indexes matrices by arbitrary finite types rather than $1,\\dots,n$, and defines the determinant by the Leibniz formula."
 }
},
dfn: {
 featured: ["f:dfn:exp", "f:dfn:abs"],
 name: "Differentiable Functions",
 summary: "Calculus: functions $\\R\\to\\R$ with the three definitions that the order and completeness of $\\R$ make possible, the limit, the derivative and the Riemann integral, and the theorems that connect them. Nothing is assumed beyond [[rf]]; the box adds definitions only, and its theorems are the first-year calculus course.",
 symbols: "$\\lim_{x\\to a}f(x)$; $f'(x)$ or $df/dx$; $\\int_a^b f(x)\\,dx$.",
 definitions: "Limit: $f(x)\\to L$ as $x\\to a$ if for every $\\varepsilon>0$ there is $\\delta>0$ with $|f(x)-L|<\\varepsilon$ whenever $0<|x-a|<\\delta$. Continuity at $a$: $\\lim_{x\\to a}f(x)=f(a)$. Derivative: $f'(a)=\\lim_{h\\to0}(f(a+h)-f(a))/h$ when it exists; differentiable; $C^k$ ($k$ times continuously differentiable), $C^\\infty$ (smooth). Riemann integral $\\int_a^b f$: the common value of the upper and lower sums over partitions, when they agree. Antiderivative. Taylor polynomial. Several variables: partial derivatives, the gradient, the differential as the best linear approximation, multiple integrals ([[rn]] with the same definitions).",
 axioms: [
  "None: limits, derivatives and integrals are defined from $<$, $+$, $\\cdot$ and the completeness of $\\R$."
 ],
 theorems: [
  "Rules: the derivative is linear, $(fg)'=f'g+fg'$, $(f\\circ g)'=(f'\\circ g)\\,g'$; differentiable implies continuous, not conversely ($|x|$ at $0$).",
  "Mean value theorem: $f(b)-f(a)=f'(c)(b-a)$ for some $c\\in(a,b)$ when $f$ is continuous on $[a,b]$ and differentiable inside; hence $f'=0$ implies $f$ constant, and $f'>0$ implies increasing.",
  "Fundamental theorem of calculus: if $f$ is continuous, $F(x)=\\int_a^x f$ is differentiable with $F'=f$, and $\\int_a^b f=G(b)-G(a)$ for any antiderivative $G$; so on continuous functions differentiation and integration are inverse to each other, up to the constant of integration.",
  "Every continuous function on $[a,b]$ is Riemann integrable, bounded, and attains its maximum and minimum (extreme value theorem) and every intermediate value.",
  "Taylor: $f(x)=\\sum_{k\\le n}f^{(k)}(a)(x-a)^k/k!+R_n$ with $R_n=f^{(n+1)}(c)(x-a)^{n+1}/(n+1)!$; the exponential, sine and cosine are their own Taylor series everywhere.",
  "Weierstrass: there is a continuous function that is differentiable at no point; continuity is far weaker than differentiability."
 ],
 comments: [
  "One parent, [[rf]], one definitions arrow. The derivative is where the continuum branch earns its name: a limit is a statement about convergence, and [[rr]] supplies the completeness that makes the fundamental theorem true (it fails over $\\Q$). The smooth functions $C^\\infty(\\R)$ are the space on which [[do]] acts, which is why that box now hangs from this one.",
  "Multivariable calculus is this box over [[rn]]: partial derivatives, the Jacobian, the chain rule in matrix form ([[mat]]), the integral over regions; vector calculus (div, grad, curl, Stokes) is the same again phrased with [[ts]].",
  "The Lebesgue integral of [[mea]] extends the Riemann integral and agrees with it on continuous functions; the Riemann integral is the one defined from $\\R$ alone, which is why it is here and the other is there."
 ],
 modelcomments: [
  "Models: polynomials, $e^x$ (its own derivative), $\\sin$ and $\\cos$, and $x^2\\sin(1/x)$ with the value $0$ at $x=0$ (differentiable everywhere, derivative not continuous at $0$). Related non-models, listed because the theorems above are about them: $|x|$ (continuous, not differentiable at $0$), the Weierstrass function (continuous, nowhere differentiable), the indicator of $\\Q$ on $[0,1]$ (not Riemann integrable: every upper sum is $1$ and every lower sum $0$)."
 ],
 lean: {
  code: "def HasDerivAt (f : 𝕜 → F) (f' : F) (x : 𝕜) : Prop := HasFDerivAt f (smulRight 1 f') x\nnoncomputable def deriv (f : 𝕜 → F) (x : 𝕜) : F := fderiv 𝕜 f x 1\ntheorem intervalIntegral.integral_eq_sub_of_hasDerivAt\n    (hderiv : ∀ x ∈ uIcc a b, HasDerivAt f (f' x) x) (hint : IntervalIntegrable f' volume a b) :\n    ∫ y in a..b, f' y = f b - f a",
  notes: [
   "Derivatives are `HasDerivAt` and `deriv` (special cases of the Fréchet derivative `fderiv`), with the rules `deriv_add`, `deriv_mul` and the chain rule; `ContDiff 𝕜 n f` is $C^n$. The mean value theorem is `exists_hasDerivAt_eq_slope`, Taylor `taylor_mean_remainder_lagrange`, $|x|$ not differentiable at $0$ `not_differentiableAt_abs_zero`, the exponential `Real.hasDerivAt_exp`.",
   "Mathlib has no Riemann integral as such: `∫ x in a..b, f x` is the Lebesgue (Bochner) integral over the interval, and the fundamental theorem is `intervalIntegral.integral_eq_sub_of_hasDerivAt` with `integral_hasDerivAt_right` for the other direction; continuous functions are integrable by `Continuous.intervalIntegrable`. The Weierstrass function is not in Mathlib."
  ],
  diff: "Mathlib takes the Lebesgue integral and the Fréchet derivative as primitive and recovers the one-variable notions as special cases; this entry defines the Riemann integral from $\\R$ alone, which is the order the course follows."
 }
},
mod: {
 featured: ["f:mod:npa", "f:mod:lzfc"],
 concept: true,
 name: "Models",
 summary: "A model of a theory $T$ is a presentation $P$ in which every sentence of $T$ is true, $P\\models T$: a theory and a presentation are its two inputs, and its underlying structure $[P]$ is what the theory describes. Model theory, the study of this relation, is the content of this entry.",
 symbols: "None. Formal systems are coded as sets: symbols as elements, strings as finite sequences, WFFs and proofs by recursion.",
 definitions: "A language $\\mathcal L$: constant, function and relation symbols with arities. An $\\mathcal L$-structure, that is, a presentation ([[pres]]) with signature $\\mathcal L$: $\\mathfrak M=(M,c^{\\mathfrak M},f^{\\mathfrak M},R^{\\mathfrak M})$. Satisfaction $\\mathfrak M\\models\\varphi$ by Tarski's recursion on $\\varphi$ (1933). $\\mathfrak M$ is a model of $T$ if every sentence of $T$ is true in it. Elementary equivalence; isomorphism (which implies it, not conversely).",
 axioms: [
 ],
 theorems: [
  "Completeness: $T\\models\\varphi$ iff $T\\vdash\\varphi$; hence compactness: $T$ has a model iff every finite subset does.",
  "Löwenheim–Skolem: a theory with an infinite model has models of every infinite cardinality $\\ge|L|$ (so no first-order theory pins down $\\N$ or $\\R$).",
  "Isomorphic structures are elementarily equivalent.",
  "The converse fails (nonstandard models).",
  "Łoś: a sentence holds in an ultraproduct iff it holds in almost all factors.",
  "Vaught's test: a $\\kappa$-categorical theory without finite models is complete."
 ],
 comments: [
  "Drawn between [[th]] and [[struct]]: a model is a theory together with a structure that satisfies it, its presentation ([[pres]]) carrying the interpretation of the signature; forgetting the theory leaves the structure. Every red box of this atlas is a model in this sense of the box it hangs from, and the models of a box are not automatically models of its children.",
  "These explain phenomena met elsewhere in the tree: nonstandard models of [[nn]] and [[zz]], countable models of [[sets]], non-Archimedean models of the first-order theory of [[rr]]. Categoricity is the exception, reserved for finite structures and second-order axioms.",
  "Tarski's undefinability theorem: truth in $\\mathfrak M$ is not definable inside $\\mathfrak M$ once $\\mathfrak M$ interprets arithmetic."
 ],
 modelcomments: [
  "A red box on the model pages is a model in this sense of the formal system it is attached to; its lookup tables or construction are the interpretation."
 ],
 lean: {
  code: "class FirstOrder.Language.Structure (L : Language) (M : Type w) where\n  funMap : ∀ {n}, L.Functions n → (Fin n → M) → M\n  RelMap : ∀ {n}, L.Relations n → (Fin n → M) → Prop\ndef FirstOrder.Language.BoundedFormula.Realize (φ : L.BoundedFormula α n) (v : α → M) (xs : Fin n → M) : Prop  -- Tarski's recursion\nclass FirstOrder.Language.Theory.Model (T : L.Theory) (M : Type w) [L.Structure M] : Prop where\n  realize_of_mem : ∀ φ ∈ T, M ⊨ φ",
  notes: [
   "This is the one box whose Lean form is literally the atlas's definition: an `L`-structure interprets each symbol, `Realize` is Tarski's recursion, `M ⊨ T` is the class `Theory.Model`. Elementary equivalence `ElementarilyEquivalent`, elementary embeddings `L.ElementaryEmbedding`, substructures, ultraproducts (`FirstOrder.Language.Ultraproduct.structure`, with Łoś's theorem), compactness (`Theory.isSatisfiable_iff_isFinitelySatisfiable`), the Löwenheim–Skolem theorems (`exists_elementarySubstructure_card_eq`, `exists_elementaryEmbedding_card_eq`), Skolemization and Fraïssé limits are in `Mathlib/ModelTheory`.",
   "Mathlib's `Structure` is a class on a type `M`, so a model is a type with an instance, the same convention as for the algebraic classes: `Ring R` is in effect `Structure ring_language R` plus the ring axioms, and `Mathlib/ModelTheory/Algebra` builds that bridge (`FirstOrder.Ring`)."
  ],
  diff: "None of substance: the two definitions coincide. One difference of scale: the atlas's models live in a set-theoretic universe, Mathlib's in `Type w` for a universe level `w`, and the Löwenheim–Skolem statements are phrased with `Cardinal` rather than with cardinalities of sets."
 }
},
top: {
 featured: ["f:top:rn", "m:sier"],
 name: "Topological Spaces",
 summary: "A topological space is a set with a distinguished family of open subsets closed under arbitrary unions and finite intersections.",
 symbols: "A constant $\\tau\\subseteq\\mathcal P(X)$, the topology (equivalently a unary predicate \"open\").",
 definitions: "Closed set; closure, interior, boundary; neighborhood; basis; continuous map (preimages of open sets are open); homeomorphism; Hausdorff, compact, connected; product and subspace topologies; convergence.",
 axioms: [
  "$\\varnothing\\in\\tau$ and $X\\in\\tau$",
  "$\\mathcal U\\subseteq\\tau\\imp\\bigcup\\mathcal U\\in\\tau$",
  "$U,V\\in\\tau\\imp U\\cap V\\in\\tau$"
 ],
 theorems: [
  "Closed sets are closed under finite unions and arbitrary intersections.",
  "$\\overline A$ is the smallest closed set containing $A$.",
  "Compositions of continuous maps are continuous.",
  "Continuous images of compact (connected) spaces are compact (connected).",
  "A compact subset of a Hausdorff space is closed.",
  "A closed subset of a compact space is compact.",
  "A continuous bijection from compact to Hausdorff is a homeomorphism.",
  "Tychonoff: products of compact spaces are compact (equivalent to Choice).",
  "Heine–Borel: in $\\R^n$, compact means closed and bounded.",
  "Urysohn's lemma: in a normal space disjoint closed sets are separated by a continuous function; Urysohn metrization.",
  "Tietze: a bounded continuous real function on a closed subset of a normal space extends continuously, with the same bound.",
  "Baire: in a complete metric space, or a locally compact Hausdorff space, a countable intersection of dense open sets is dense.",
  "Stone--Čech: every topological space $X$ has a universal continuous map to a compact Hausdorff space $\\beta X$ through which every continuous map from $X$ to a compact Hausdorff space factors; it is an embedding (a compactification in the proper sense) exactly when $X$ is Tychonoff."
 ],
 comments: [
  "Every metric induces a topology through its open balls ([[ms]]); the Borel $\\sigma$-algebra generated by $\\tau$ is the bridge to [[mea]]; charts into $\\R^n$ lead to [[rm]].",
  "Convergence in a topological space is defined through neighborhoods, and Mathlib defines it through filters: the neighborhood filter `nhds x` of a point, and `Filter.Tendsto f l l'` for \"$f$ tends to $l'$ along $l$\". One definition then covers sequences, limits at a point, limits at infinity and uniform limits, and every limit theorem of this atlas is stated in that form in Mathlib; the filters themselves are not a structure of the tree, only its universal tool for limits."
 ],
 modelcomments: [
  "Models: $\\R^n$ with open balls, the discrete and indiscrete topologies on any set, product spaces, the Cantor set, the Zariski topology. Maximally non-categorical."
 ],
 lean: {
  code: "class TopologicalSpace (X : Type u) where\n  IsOpen : Set X → Prop\n  isOpen_univ : IsOpen Set.univ\n  isOpen_inter : ∀ s t, IsOpen s → IsOpen t → IsOpen (s ∩ t)\n  isOpen_sUnion : ∀ s : Set (Set X), (∀ t ∈ s, IsOpen t) → IsOpen (⋃₀ s)\n-- separation and compactness as mixins:\nclass T2Space (X) [TopologicalSpace X] : Prop where t2 : Pairwise fun x y => ∃ u v, IsOpen u ∧ IsOpen v ∧ x ∈ u ∧ y ∈ v ∧ Disjoint u v\nclass CompactSpace (X) [TopologicalSpace X] : Prop where isCompact_univ : IsCompact Set.univ",
  notes: [
   "This entry's three axioms are the three fields, with the open sets given as a predicate `IsOpen` on `Set X` (the empty union gives `∅` open, so that axiom is a theorem). Continuity `Continuous f` is preimages of open sets, `Homeomorph X Y` is bundled, and the properties of this entry are `Prop`-mixins: `T0Space` to `T5Space`, `CompactSpace`, `ConnectedSpace`, `SecondCountableTopology`, `LocallyCompactSpace`. Filters (`Filter`, `nhds x`, `Tendsto`) are Mathlib's main tool for convergence, replacing sequences and nets.",
   "Key theorems: `isClosed_iInter`? (`isClosed_sInter`), `Continuous.comp`, `IsCompact.image`, `IsConnected.image`, `IsCompact.isClosed` (in `T2Space`), `IsClosed.isCompact`, `Continuous.homeoOfEquivCompactToT2`, Tychonoff `isCompact_pi_infinite`/`CompactSpace` instance for `Π i, X i`, Heine–Borel `Metric.isCompact_iff_isClosed_bounded` for proper spaces, Urysohn `exists_continuous_zero_one_of_isClosed`, metrization `TopologicalSpace.metrizableSpace_of_t3_secondCountable`."
  ],
  diff: "Identical axioms; the only differences are of style: open sets as a predicate rather than a family `τ ⊆ 𝒫(X)`, the entry's `∅ ∈ τ` as a theorem, and convergence phrased with filters. The entry's parent arrow from `Sets` (quantification over subsets) is realized by `Set X` being a type, so no set theory is invoked."
 }
},
mea: {
 featured: ["f:mea:leb", "f:mea:coin"],
 name: "Measure Spaces",
 summary: "A measure space is a set with a $\\sigma$-algebra $\\Sigma$ of measurable sets and a countably additive measure $\\mu$ on $\\Sigma$ with values in $[0,\\infty]$: a triple $(X,\\Sigma,\\mu)$, which needs no topology. The tree reaches it from [[top]] because on a topological space the standard $\\Sigma$ is constructed from the topology: the Borel $\\sigma$-algebra generated by the open sets, or a larger one containing it (the Lebesgue $\\sigma$-algebra, its completion, is strictly larger); the axiom below asks only that $\\Sigma$ contain $\\tau$.",
 symbols: "A constant $\\Sigma$ (the $\\sigma$-algebra) and a function symbol $\\mu$.",
 definitions: "$\\sigma$-algebra: contains $X$, closed under complement and countable union. Borel $\\sigma$-algebra: the smallest one containing $\\tau$. Measurable function; Lebesgue integral $\\int f\\,d\\mu$; null set and \"almost everywhere\"; probability space ($\\mu(X)=1$); $L^p$ spaces; product measure.",
 axioms: [
  "$\\Sigma$ is a $\\sigma$-algebra on $X$ (on the route from [[top]], one containing $\\tau$; the general notion drops this), and $\\mu:\\Sigma\\to[0,\\infty]$",
  "$\\mu(\\varnothing)=0$",
  "$\\mu\\big(\\bigcup_n A_n\\big)=\\sum_n\\mu(A_n)$ for pairwise disjoint $A_n\\in\\Sigma$"
 ],
 theorems: [
  "Monotonicity $A\\subseteq B\\imp\\mu(A)\\le\\mu(B)$.",
  "Countable subadditivity.",
  "Continuity from below and, for finite measure, from above.",
  "Monotone and dominated convergence theorems.",
  "Fatou's lemma: for nonnegative measurable $f_n$, $\\int\\liminf f_n\\le\\liminf\\int f_n$; limits and integrals may be exchanged under monotonicity (monotone convergence) or domination (dominated convergence).",
  "Carathéodory: a countably additive premeasure on an algebra extends to the $\\sigma$-algebra it generates, uniquely if it is $\\sigma$-finite; this builds Lebesgue measure, the unique translation-invariant Borel measure on $\\R^n$ that is finite on compact sets and has $\\mu([0,1]^n)=1$.",
  "Fubini–Tonelli: on a product of $\\sigma$-finite measure spaces, double integrals of integrable (Fubini) or nonnegative (Tonelli) measurable functions may be computed iteratively in either order.",
  "With Choice there are non-measurable subsets of $\\R$ (Vitali).",
  "Radon--Nikodym: if $\\mu$ and $\\nu$ are $\\sigma$-finite and $\\nu$ is absolutely continuous with respect to $\\mu$, then $\\nu$ has a density with respect to $\\mu$.",
  "Egorov: on a finite measure space, almost-everywhere convergence is uniform outside a set of arbitrarily small measure.",
  "Lebesgue differentiation: for a locally integrable function almost every point is a Lebesgue point.",
  "Haar: every locally compact Hausdorff group carries a nonzero left-invariant regular Borel measure, unique up to a positive constant.",
  "Vitali covering theorem: if a family of closed balls covers a set $A\\subseteq\\R^n$ finely (every point of $A$ lies in balls of the family of arbitrarily small radius), it has a countable disjoint subfamily covering almost all of $A$."
 ],
 comments: [
  "Two parents: [[top]] for the Borel $\\sigma$-algebra and [[rr]] for the values, since countable sums and $\\infty$ need the completed real line. A measurable space $(X,\\Sigma)$ without $\\mu$ is the intermediate notion.",
  "Probability theory is this box with $\\mu(X)=1$ (Kolmogorov 1933); Gleason's theorem (1957) makes the Born rule a measure on the projections of a [[hs]]."
 ],
 modelcomments: [
  "Lebesgue measure on $\\R^n$ exists, is translation-invariant and unique up to scale (Lebesgue 1902; Haar 1933 on locally compact groups). Other basic models: counting measure, Dirac measure, Gaussian measure."
 ],
 lean: {
  code: "class MeasurableSpace (α : Type u) where\n  MeasurableSet' : Set α → Prop\n  measurableSet_empty : MeasurableSet' ∅\n  measurableSet_compl : ∀ s, MeasurableSet' s → MeasurableSet' sᶜ\n  measurableSet_iUnion : ∀ f : ℕ → Set α, (∀ i, MeasurableSet' (f i)) → MeasurableSet' (⋃ i, f i)\nstructure MeasureTheory.Measure (α : Type u) [MeasurableSpace α] extends OuterMeasure α where\n  m_iUnion ⦃f : ℕ → Set α⦄ : (∀ i, MeasurableSet (f i)) → Pairwise (Disjoint on f) → toOuterMeasure (⋃ i, f i) = ∑' i, toOuterMeasure (f i)\n  trim_le : toOuterMeasure.trim ≤ toOuterMeasure\nclass MeasureTheory.MeasureSpace (α : Type u) extends MeasurableSpace α where\n  volume : Measure α",
  notes: [
   "The $\\sigma$-algebra is the class `MeasurableSpace` (this entry's first axiom, stated with countable unions of a sequence), and a measure is a *structure*, `Measure α`, defined as an outer measure (defined on all sets, with values in `ℝ≥0∞`) that is countably additive on measurable sets and determined by them (`OuterMeasure.trim`); this entry's `μ(∅) = 0` is part of `OuterMeasure`. `MeasureSpace` bundles one chosen measure `volume`, the way the atlas bundles $(X,\\Sigma,\\mu)$. The Borel $\\sigma$-algebra is `borel X` with the mixin `BorelSpace`, and Lebesgue measure is `MeasureTheory.volume` on `ℝ` and `ℝⁿ` built from the Stieltjes/Carathéodory machinery (`Mathlib/MeasureTheory/Measure/Lebesgue`).",
   "Theorems: `measure_mono`, `measure_iUnion_le`, `tendsto_measure_iUnion_atTop`, monotone and dominated convergence `lintegral_iSup`/`MeasureTheory.tendsto_integral_of_dominated_convergence`, Fatou `lintegral_liminf_le`, Carathéodory `MeasureTheory.OuterMeasure.caratheodory` and extension `Measure.ofMeasurable`, Fubini `MeasureTheory.integral_prod`, uniqueness of Haar/Lebesgue measure `MeasureTheory.Measure.haarMeasure_unique` and `measure_isAddHaarMeasure_eq_smul_of_isOpen`; the Vitali set is not in Mathlib."
  ],
  diff: "Two differences of design. Measures are defined on all sets as outer measures and then restricted, rather than on the $\\sigma$-algebra only; this makes `μ s` always defined and simplifies statements. Off the measurable sets the value is not arbitrary: `μ s` is the outer measure induced by the values on $\\Sigma$, the infimum of `μ t` over measurable `t ⊇ s` (`measure_eq_iInf`), which is monotone and countably subadditive on all sets but countably additive only on $\\Sigma$, where this entry's third axiom lives. And values lie in `ℝ≥0∞` (`ENNReal`) with `∞` as an element, so `[0,∞]` of this entry is a type with its own arithmetic. The atlas's two parents (topological spaces for the Borel sets, the reals for the values) are the mixin `BorelSpace` and the type `ENNReal`."
 }
},
rf: {
 featured: ["f:rf:smooth", "f:rf:poly"],
 name: "Real Functions",
 summary: "Real functions are functions from subsets of $\\R$ to $\\R$ with pointwise operations. The box adds no axioms, only the vocabulary of analysis.",
 symbols: "None.",
 definitions: "$f:D\\to\\R$, $D\\subseteq\\R$; pointwise $f+g$, $fg$, $\\lambda f$ (so functions form a commutative ring and a real vector space). Continuous; differentiable, $f'$, $C^k$, $C^\\infty$; analytic; Riemann and Lebesgue integrable; polynomials, $\\exp$, $\\log$, $\\sin$ by power series; function spaces $C(\\R)$, $C^\\infty(\\R)$, $L^p(\\R)$; test functions (smooth with compact support).",
 axioms: [
  "None."
 ],
 theorems: [
  "Intermediate value and extreme value theorems: a continuous function on $[a,b]$ takes every value between $f(a)$ and $f(b)$ and attains its maximum.",
  "The mean value theorem, the fundamental theorem of calculus and Taylor's theorem with remainder are stated, with their hypotheses, in [[dfn]], the box that defines the derivative and the Riemann integral.",
  "A power series is $C^\\infty$ inside its radius of convergence.",
  "Weierstrass: polynomials are uniformly dense in $C[a,b]$; and a continuous function can be nowhere differentiable.",
  "Uniform limits of continuous functions are continuous.",
  "Integration commutes with uniform convergence on $[a,b]$. Differentiation: if the $f_n$ are differentiable on $[a,b]$, the $f_n'$ converge uniformly on $[a,b]$ and $f_n(x_0)$ converges at one point $x_0$, then the $f_n$ converge uniformly to a differentiable $f$ with $f'=\\lim f_n'$. Neither hypothesis can be dropped: $f_n(x)=\\sin(nx)/n$ converges uniformly to $0$ while $f_n'(x)=\\cos(nx)$ does not converge, and $f_n(x)=n$ has $f_n'=0$ converging uniformly while $f_n$ converges nowhere.",
  "Rolle: between two zeros of a differentiable function lies a zero of its derivative.",
  "Cauchy's mean value theorem: $(f(b)-f(a))g'(c)=(g(b)-g(a))f'(c)$ for some $c$.",
  "L'Hôpital: if $f,g\\to0$ (or both $\\to\\infty$) at the point, $g'\\ne0$ nearby, and $\\lim f'/g'$ exists, then $\\lim f/g=\\lim f'/g'$.",
  "Substitution: $\\int_a^b f(\\varphi(x))\\varphi'(x)\\,dx=\\int_{\\varphi(a)}^{\\varphi(b)}f$.",
  "Arzelà--Ascoli: a bounded equicontinuous set of functions on a compact space is relatively compact in the sup norm.",
  "Stone--Weierstrass: a subalgebra of real $C(K)$ that separates points and contains the constants is dense; for complex scalars the subalgebra must also be closed under complex conjugation."
 ],
 comments: [
  "The intermediate value theorem is equivalent to the least upper bound axiom of [[rr]] and fails over $\\Q$; analysis is where the second-order axiom of the reals does its work.",
  "There are $2^{2^{\\aleph_0}}$ real functions but only $2^{\\aleph_0}$ continuous ones (determined by their values on $\\Q$). Most continuous functions are nowhere differentiable (Banach 1931, by Baire category).",
  "Distributions, the continuous linear functionals on test functions, are the next natural box."
 ],
 lean: {
  code: "-- No structure to define: real functions are the function type  ℝ → ℝ.\ndef Continuous (f : X → Y) : Prop := ∀ s, IsOpen s → IsOpen (f ⁻¹' s)\ndef deriv (f : 𝕜 → F) (x : 𝕜) : F := fderiv 𝕜 f x 1\ndef ContDiff (𝕜) (n : WithTop ℕ∞) (f : E → F) : Prop\ndef AnalyticAt (𝕜) (f : E → F) (x : E) : Prop\n-- function spaces:  C(ℝ, ℝ),  C^n via ContDiff,  Lp,  ContDiffMapSupportedIn? (test functions as  𝓓 in progress)",
  notes: [
   "The snippet is a sketch, not a checked declaration: the question mark marks a name not verified against Mathlib.",
   "As in the atlas, there are no axioms: `ℝ → ℝ` is a type, and the regularity classes are predicates (`Continuous`, `Differentiable ℝ`, `ContDiff ℝ n`, `AnalyticAt ℝ`) or bundled spaces (`C(ℝ, ℝ)` continuous maps with the compact-open topology, `BoundedContinuousFunction`, `MeasureTheory.Lp`). Derivatives are Fréchet derivatives `fderiv` specialized (`deriv`), integration is the Bochner integral `∫ x, f x ∂μ` and the interval integral `∫ x in a..b, f x`; `Real.exp`, `Real.log`, `Real.sin` are defined through `Complex.exp` by power series (`Complex.exp` as `CauSeq.lim` of partial sums).",
   "Key theorems: `intermediate_value_Icc`, `IsCompact.exists_isMaxOn`, `exists_deriv_eq_slope` (mean value), `intervalIntegral.integral_eq_sub_of_hasDerivAt` (fundamental theorem of calculus), `taylor_mean_remainder_lagrange`, Weierstrass approximation `polynomialFunctions_closure_eq_top`, `TendstoUniformlyOn.continuousOn`, and Weierstrass's nowhere-differentiable function is not in Mathlib."
  ],
  diff: "None of substance; Mathlib is far more general (functions between normed spaces over `ℝ` or `ℂ`, derivatives as bounded linear maps, integrals with respect to any measure), and the atlas's one-variable picture is the special case. Distributions, the dual of this entry's test functions, are only beginning to appear in Mathlib (`SchwartzMap` exists; the space `𝓓` and its dual do not yet)."
 }
},
rn: {
 featured: ["f:rn:r3"],
 name: "$n$D Real Vector Spaces",
 summary: "The theory of vector spaces of dimension $n$ over $\\R$; categorical for each fixed $n$, with model $\\R^n$, the $n$-tuples of reals with componentwise operations.",
 symbols: "None.",
 definitions: "$\\R^n:=\\{( x_1,\\dots,x_n):x_i\\in\\R\\}$; componentwise $+$ and scalar multiplication; standard basis $e_1,\\dots,e_n$; dot product $x\\cdot y:=\\sum x_iy_i$; Euclidean norm and distance; open balls, hence a topology; angles.",
 axioms: [
  "As a specialization of vector spaces: $F=\\R$ and the first-order sentence \"dimension $n$\"; categorical, so the two parents agree."
 ],
 theorems: [
  "Cauchy–Schwarz $|x\\cdot y|\\le\\|x\\|\\,\\|y\\|$, the triangle inequality, and Pythagoras $\\|x+y\\|^2=\\|x\\|^2+\\|y\\|^2$ for $x\\cdot y=0$.",
  "Every basis of $\\R^n$ has $n$ elements.",
  "Every linearly independent set extends to a basis.",
  "Every subspace has an orthonormal basis (Gram–Schmidt).",
  "All norms on $\\R^n$ are equivalent.",
  "$\\R^n$ is complete, and a set is compact iff closed and bounded (Heine–Borel).",
  "Invariance of dimension: $\\R^m$ and $\\R^n$ are homeomorphic only for $m=n$ (Brouwer)."
 ],
 comments: [
  "With the dot product it is the finite-dimensional case of [[hs]] and the model of Euclidean geometry; [[rm]] are spaces locally like $\\R^n$, and physical spacetime is modeled on $n=4$."
 ],
 lean: {
  code: "-- ℝⁿ as a vector space: the Pi type\nFin n → ℝ                      -- Module ℝ (Fin n → ℝ) by the componentwise instances\n-- ℝⁿ with the Euclidean norm: a type synonym\nabbrev EuclideanSpace (𝕜 : Type*) (n : Type*) : Type _ := PiLp 2 (fun _ : n => 𝕜)\n-- so ℝⁿ is  EuclideanSpace ℝ (Fin n)",
  notes: [
   "`Fin n → ℝ` carries the vector-space structure by the componentwise (`Pi`) instances, with `Module.finrank_fin_fun : finrank ℝ (Fin n → ℝ) = n` and the standard basis `Pi.basisFun`. The default norm on a Pi type is the sup norm, so the Euclidean structure is a separate type synonym, `EuclideanSpace ℝ (Fin n)`, that is `PiLp 2`: an inner product space with `EuclideanSpace.norm_eq` (the square root of the sum of squares) and the orthonormal basis `EuclideanSpace.basisFun`. This is the categorical box of the tree in a nutshell: one type, one dimension, one instance.",
   "Theorems: Cauchy--Schwarz `abs_real_inner_le_norm`; the triangle inequality `norm_add_le`; Pythagoras `norm_add_sq_eq_norm_sq_add_norm_sq_iff_real_inner_eq_zero`; Heine--Borel through the `ProperSpace` instance and `Metric.isCompact_iff_isClosed_bounded`; every linear map out of a finite-dimensional space is continuous, `LinearMap.continuous_of_finiteDimensional`, and all norms are equivalent; Gram--Schmidt `InnerProductSpace.gramSchmidt`; every finite-dimensional real inner product space is isometric to a `EuclideanSpace`, by `OrthonormalBasis.repr` of `stdOrthonormalBasis`. Topological invariance of dimension (Brouwer) is not in mathlib at the time of writing; the linear version is `LinearEquiv.finrank_eq`."
  ],
  diff: "Identical as a type; Mathlib separates the sup-norm Pi type from the Euclidean type synonym `EuclideanSpace ℝ (Fin n)`, where the atlas has one box. Brouwer's invariance of dimension is not formalized."
 }
},
cn: {
 featured: ["f:cn:c2"],
 name: "$n$D Complex Vector Spaces",
 summary: "The theory of vector spaces of dimension $n$ over $\\C$; categorical for each fixed $n$, with model $\\C^n$, the $n$-tuples of complex numbers with componentwise operations.",
 symbols: "None.",
 definitions: "$n$-tuples with componentwise operations; Hermitian inner product $\\langle z,w\\rangle:=\\sum\\bar z_iw_i$; norm; unitary maps; realification $\\C^n\\cong\\R^{2n}$.",
 axioms: [
  "As a specialization of vector spaces: $F=\\C$ and \"dimension $n$\"; categorical."
 ],
 theorems: [
  "Cauchy–Schwarz $|\\langle z,w\\rangle|\\le\\|z\\|\\,\\|w\\|$; $\\|z\\|^2=\\sum|z_i|^2$.",
  "Unitary maps preserve $\\langle\\cdot,\\cdot\\rangle$.",
  "Every linear operator on $\\C^n$ has an eigenvalue (the characteristic polynomial splits, by [[cc]]).",
  "Every operator is triangularizable (Schur).",
  "Spectral theorem: normal operators ($TT^*=T^*T$) are unitarily diagonalizable, with real eigenvalues if self-adjoint.",
  "$\\C^n\\cong\\R^{2n}$ as real spaces.",
  "$\\mathrm{Re}\\langle z,w\\rangle$ is the Euclidean product."
 ],
 comments: [
  "With the Hermitian product it is the Hilbert space of an $n$-level quantum system; $U(n)$ acts on it, and for $n=2$ so does $SU(2)$.",
  "A real vector space of even dimension with a complex structure $J$ ($J^2=-1$) is a complex vector space; holomorphic charts on $\\C^n$ lead to complex manifolds."
 ],
 lean: {
  code: "Fin n → ℂ                      -- Module ℂ (Fin n → ℂ), and Module ℝ by restriction of scalars\nEuclideanSpace ℂ (Fin n)       -- PiLp 2 with the Hermitian inner product ⟪z, w⟫ = ∑ conj (z i) * w i",
  notes: [
   "As for `ℝⁿ`, with `ℂ` in place of `ℝ`; the inner product is conjugate-linear in the first argument (`inner_conj_symm`, `inner_smul_left`), the mathlib convention, which matches this entry. Realification: `Complex.finrank_real_complex : finrank ℝ ℂ = 2` and `Module.finrank_fin_fun` give dimension `2n` over `ℝ`; `Complex.reCLM`, `Complex.imCLM` are the real and imaginary parts as linear maps.",
   "Theorems: the fundamental theorem of algebra `Complex.exists_root` and the instance `Complex.isAlgClosed`; every operator on a nonzero finite-dimensional space over an algebraically closed field has an eigenvalue, `Module.End.exists_eigenvalue`; the spectral theorem `LinearMap.IsSymmetric.eigenvectorBasis` with `𝕜 = ℂ`; unitary matrices `Matrix.unitaryGroup n ℂ` preserve the inner product (`Matrix.mem_unitaryGroup_iff`); Cauchy--Schwarz `norm_inner_le_norm`. Instances: `EuclideanSpace ℂ (Fin 2)` is the qubit."
  ],
  diff: "As for `ℝⁿ`; the Hermitian product is conjugate-linear in the first argument on both sides."
 }
},
lo: {
 featured: ["f:lo:pauli", "f:lo:mult"],
 name: "Linear Operators",
 summary: "A linear operator is a map between vector spaces that preserves linear combinations. The box adds no axioms; it names the maps, their composition and their invariants.",
 symbols: "None.",
 definitions: "$T:V\\to W$ is linear if $T(\\lambda u\\oplus\\mu v)=\\lambda T(u)\\oplus\\mu T(v)$. $\\mathrm{Hom}(V,W)$ is a vector space; $\\mathrm{End}(V)$ under composition is a ring; $GL(V)$ is a group. Kernel, image, rank; matrix of $T$ in chosen bases; determinant, trace, eigenvalue, eigenvector, spectrum; projection; and, when $V$ carries an inner product ([[ips]]), the adjoint $T^*$ with $\\langle Tu,v\\rangle=\\langle u,T^*v\\rangle$, self-adjoint, unitary and normal operators.",
 axioms: [
  "None."
 ],
 theorems: [
  "Rank–nullity.",
  "For $T\\colon V\\to V$ with $V$ finite-dimensional: invertible iff injective iff surjective iff $\\det T\\ne0$ (for $T\\colon V\\to W$ one needs $\\dim V=\\dim W$).",
  "In finite dimension: $\\det(ST)=\\det S\\,\\det T$, $\\mathrm{tr}(ST)=\\mathrm{tr}(TS)$.",
  "Eigenvectors of distinct eigenvalues are linearly independent.",
  "Cayley–Hamilton: an endomorphism of a finite-dimensional space satisfies its own characteristic polynomial.",
  "Jordan normal form for endomorphisms of a finite-dimensional space over an algebraically closed field.",
  "Spectral theorem: a self-adjoint operator on a finite-dimensional real or complex inner-product space, or a normal operator ($TT^*=T^*T$) on a finite-dimensional complex one, has an orthonormal eigenbasis; a real normal operator need not (a rotation of $\\R^2$ by $90^\\circ$ has no real eigenvector) and only decomposes into $1\\times1$ and $2\\times2$ blocks.",
  "A bounded self-adjoint operator on a Hilbert space is unitarily a multiplication operator.",
  "A linear map between finite-dimensional spaces is a matrix in chosen bases, and change of basis is conjugation.",
  "Jordan--Chevalley: over a perfect field every endomorphism of a finite-dimensional space is uniquely the sum of commuting semisimple and nilpotent parts."
 ],
 comments: [
  "$\\mathrm{End}(V)$ is a vector space that is also a ring, i.e. an [[aa]]; in finite dimension it is the matrix ring $M_n(F)$, whose theory is bi-interpretable with that of $F$.",
  "Matrix rings have zero divisors, so they are not [[dr]].",
  "In infinite dimension boundedness, closedness and domains matter; that is where [[bs]] and [[hs]] enter."
 ],
 lean: {
  code: "structure LinearMap {R S : Type*} [Semiring R] [Semiring S] (σ : R →+* S) (M M₂ : Type*)\n    [AddCommMonoid M] [AddCommMonoid M₂] [Module R M] [Module S M₂] extends AddHom M M₂ where\n  map_smul' : ∀ (r : R) (x : M), toFun (r • x) = (σ r) • toFun x\n-- notation M →ₗ[R] M₂ (σ = id);  Module.End R M := M →ₗ[R] M",
  notes: [
   "A linear map is a bundled structure: the function with proofs of additivity and homogeneity. The general form allows a ring homomorphism `σ` twisting the scalars, which gives conjugate-linear maps for free. `Module.End R M` is the ring of endomorphisms under composition, `M ≃ₗ[R] N` (`LinearEquiv`) the isomorphisms, `LinearMap.GeneralLinearGroup` the units.",
   "Theorems: `LinearMap.ker`, `LinearMap.range`, rank--nullity `LinearMap.finrank_range_add_finrank_ker`; matrices with respect to bases `LinearMap.toMatrix` and `Matrix.toLin`; `LinearMap.det`, `LinearMap.trace`, `LinearMap.det_comp`, `LinearMap.trace_mul_comm`; eigenvalues `Module.End.HasEigenvalue`, eigenspaces `Module.End.eigenspace`, independence `Module.End.eigenspaces_iSupIndep`; Cayley--Hamilton `LinearMap.aeval_self_charpoly`; the spectral theorem for symmetric operators in finite dimension `LinearMap.IsSymmetric.eigenvectorBasis`, and for bounded self-adjoint operators the continuous functional calculus (`ContinuousFunctionalCalculus`); the Jordan--Chevalley decomposition `Module.End.exists_isNilpotent_isSemisimple`. The Jordan normal form itself is not in mathlib at the time of writing.",
   "Instances: `Matrix.mulVecLin` (a matrix acting on `Fin n → K`), `Polynomial.derivative` as a linear map, `fderiv` for derivatives between normed spaces, `LinearMap.id`, projections `LinearMap.fst`, `LinearMap.snd`."
  ],
  diff: "Identical, with Mathlib's extra generality of semilinear maps (`σ`-twisted); the Jordan normal form of this entry's theorems is absent while the Jordan–Chevalley decomposition is present."
 }
},
la: {
 featured: ["f:la:so3", "f:la:heis"],
 name: "Lie Algebras",
 summary: "A Lie algebra is a module over a commutative ring (in the classical case a vector space) with a bilinear bracket that is alternating ($[x,x]=0$, which gives antisymmetry; in characteristic $2$ antisymmetry alone is weaker) and satisfies the Jacobi identity.",
 symbols: "A binary operation $[\\cdot,\\cdot]:V\\times V\\to V$.",
 definitions: "Ideal; simple, semisimple, abelian ($[x,y]=0$); center; derived algebra $[\\mathfrak g,\\mathfrak g]$; adjoint representation $\\mathrm{ad}_x(y)=[x,y]$; structure constants $[e_i,e_j]=c_{ij}^{\\,k}e_k$; Killing form; representation.",
 axioms: [
  "$[\\cdot,\\cdot]$ is bilinear",
  "$[x,x]=0$ (hence $[x,y]=-[y,x]$)",
  "$[x,[y,z]]+[y,[z,x]]+[z,[x,y]]=0$"
 ],
 theorems: [
  "$[x,y]=-[y,x]$.",
  "$\\mathrm{ad}_x$ is a derivation and $\\mathrm{ad}$ is a representation (both restate Jacobi).",
  "Ado: every finite-dimensional Lie algebra over a field of characteristic $0$ is a Lie algebra of matrices.",
  "Lie's third theorem: every finite-dimensional real Lie algebra is the Lie algebra of some Lie group.",
  "Engel: a Lie algebra of nilpotent endomorphisms of a finite-dimensional space is simultaneously strictly upper triangularizable (the hypothesis is on the endomorphisms, not on the abstract algebra: the span of the identity is nilpotent as a Lie algebra but not triangularizable to zeros). Lie: a solvable Lie algebra of endomorphisms over an algebraically closed field of characteristic $0$ is simultaneously upper triangularizable.",
  "Cartan's criterion (finite dimension, characteristic $0$): semisimple iff the Killing form is nondegenerate.",
  "Levi (finite dimension, over a field of characteristic $0$): every such Lie algebra is a semidirect sum of its solvable radical and a semisimple subalgebra.",
  "Semisimple algebras are direct sums of simple ones.",
  "Classification of simple complex Lie algebras: $A_n,B_n,C_n,D_n,G_2,F_4,E_6,E_7,E_8$ (Killing, Cartan)."
 ],
 comments: [
  "The commutator $[A,B]=AB-BA$ turns every associative algebra, in particular $\\mathrm{End}(V)$ from [[lo]], into a Lie algebra; Ado's theorem says every finite-dimensional Lie algebra over a field arises this way. The bracket is neither associative nor unital, so a Lie algebra is an [[al]] in the broad sense of this tree (a bilinear product) but not an [[aa]]."
 ],
 modelcomments: [
  "Examples: $\\R^3$ with the cross product, which is $\\mathfrak{so}(3)\\cong\\mathfrak{su}(2)$, the Lie algebra of $SU(2)$ and of the pure quaternions under commutator ([[hh]]); the Lorentz algebra $\\mathfrak{so}(3,1)$; the Heisenberg algebra $[x,p]=i\\hbar$; the Poincaré algebra.",
  "Classification of finite-dimensional simple Lie algebras over $\\C$ (Killing 1888, Cartan 1894): $A_n,B_n,C_n,D_n$ and the exceptional $G_2,F_4,E_6,E_7,E_8$, the last five tied to [[oo]]."
 ],
 lean: {
  code: "class LieRing (L : Type v) extends AddCommGroup L, Bracket L L where\n  add_lie : ∀ x y z : L, ⁅x + y, z⁆ = ⁅x, z⁆ + ⁅y, z⁆\n  lie_add : ∀ x y z : L, ⁅x, y + z⁆ = ⁅x, y⁆ + ⁅x, z⁆\n  lie_self : ∀ x : L, ⁅x, x⁆ = 0\n  leibniz_lie : ∀ x y z : L, ⁅x, ⁅y, z⁆⁆ = ⁅⁅x, y⁆, z⁆ + ⁅y, ⁅x, z⁆⁆\n\nclass LieAlgebra (R : Type u) (L : Type v) [CommRing R] [LieRing L] extends Module R L where\n  lie_smul : ∀ (t : R) (x y : L), ⁅x, t • y⁆ = t • ⁅x, y⁆",
  notes: [
   "The bracket is the class `Bracket L L` with notation `⁅x, y⁆`; bilinearity is split into additivity (in `LieRing`) and homogeneity (in `LieAlgebra`), and the Jacobi identity is stated in the Leibniz form, which says that `⁅x, ·⁆` is a derivation; the cyclic form is the theorem `lie_jacobi`. Antisymmetry `lie_skew` is derived from `lie_self`, as in this entry.",
   "Structure: `LieSubalgebra`, `LieIdeal`, `LieModule`, homomorphisms `L →ₗ⁅R⁆ L'`; `LieRing.IsNilpotent`, `LieAlgebra.IsSolvable`, `LieAlgebra.IsSemisimple`, `LieAlgebra.HasTrivialRadical`; Engel's theorem `LieAlgebra.isEngelian_of_isNoetherian`; the Killing form `killingForm R L` and `LieAlgebra.IsKilling`; Cartan subalgebras `LieSubalgebra.IsCartanSubalgebra`, root systems `RootPairing` with `RootPairing.IsRootSystem`. Ado's theorem, the Levi decomposition and the classification of simple Lie algebras are not in mathlib at the time of writing.",
   "Instances: any associative ring with the commutator bracket, `LieRing.ofAssociativeRing` (so `Matrix n n R` gives `gl`); the classical algebras `LieAlgebra.SpecialLinear.sl`, `LieAlgebra.Orthogonal.so`, `LieAlgebra.Symplectic.sp` in `Mathlib/Algebra/Lie/Classical.lean`; abelian Lie algebras via `IsLieAbelian`; the derivations `LieDerivation R A A`."
  ],
  diff: "Mathlib states the Jacobi identity in Leibniz form (`⁅x, ⁅y, z⁆⁆ = ⁅⁅x, y⁆, z⁆ + ⁅y, ⁅x, z⁆⁆`) and derives the cyclic form and antisymmetry; this entry states $[x,x]=0$ and the cyclic Jacobi identity. Both are over a commutative ring, as this atlas's box is via `Algebras` and `Modules`."
 }
},
do: {
 featured: ["f:do:ddx", "f:do:lap"],
 name: "Differential Operators",
 summary: "A differential operator is a linear operator on spaces of smooth functions built from differentiation: $P=\\sum_{|\\alpha|\\le m}a_\\alpha(x)\\partial^\\alpha$. The box adds no axioms.",
 symbols: "None.",
 definitions: "$D=\\frac{d}{dx}$ on $C^\\infty(\\R)$ is linear; a linear differential operator of order $m$ is $\\sum_{k\\le m}a_k(x)D^k$, in $n$ variables $\\sum_{|\\alpha|\\le m}a_\\alpha(x)\\partial^\\alpha$. Symbol and principal symbol; elliptic, hyperbolic, parabolic; Laplacian $\\Delta=\\sum\\partial_i^2$ and d'Alembertian $\\Box=\\partial_t^2-\\Delta$; equations $Pu=f$; Green's functions.",
 axioms: [
  "None."
 ],
 theorems: [
  "Leibniz rule $D(fg)=(Df)g+f(Dg)$, hence $[D,x]=1$: the algebra generated by $x$ and $D$ is the Weyl algebra, which over a field of characteristic $0$ (here $\\R$) is simple and has no finite-dimensional representations; in characteristic $p$ it has a large center ($x^p$ and $D^p$ are central) and finite-dimensional representations.",
  "Local existence and uniqueness (Picard–Lindelöf) for $u'=F(x,u)$, $u(x_0)=u_0$, when $F$ is continuous and locally Lipschitz in $u$.",
  "The solutions of a linear homogeneous ODE $\\sum_{k\\le m}a_k(x)u^{(k)}=0$ with continuous coefficients and $a_m\\ne0$ on an interval form an $m$-dimensional space on that interval.",
  "Cauchy–Kovalevskaya: a Cauchy problem with analytic coefficients and data on a noncharacteristic analytic initial surface has a unique analytic solution near the surface.",
  "Elliptic regularity: solutions of $Pu=f$ with $P$ elliptic and $f$ smooth are smooth.",
  "Fundamental solutions: $\\Delta\\,\\frac{1}{|x|}=-4\\pi\\delta$ in $\\R^3$.",
  "The heat kernel and the retarded Green's function of $\\Box$.",
  "Superposition: for $P$ with constant coefficients on $\\R^n$ and a fundamental solution $G$ ($PG=\\delta$), $u=G*f$ solves $Pu=f$ for suitable $f$ (translation invariance is what makes the kernel a convolution); a variable-coefficient $P$ has instead a two-variable Green's function $G(x,y)$ with $u(x)=\\int G(x,y)f(y)\\,dy$, on a domain with boundary conditions.",
  "Gr\"onwall: a function satisfying $u'\\le Ku+\\varepsilon$ is bounded by the solution of the corresponding linear equation, which is what makes solutions of ODEs unique."
 ],
 comments: [
  "Peetre's theorem (1959): a linear operator on $C^\\infty$ that does not increase supports is a differential operator; this is the exact sense in which \"differential\" and \"local linear\" coincide.",
  "$[D,x]=1$ is the canonical commutation relation in disguise: with $p=-i\\hbar D$ it reads $[x,p]=-i\\hbar[x,D]=i\\hbar$. It has no finite-dimensional representation over a field of characteristic $0$ (taking traces, $0=\\mathrm{tr}[D,x]=\\mathrm{tr}\\,I=\\dim$), which is why quantum mechanics needs infinite-dimensional [[hs]].",
  "Two parents: [[lo]] for linearity and [[rf]] for the functions differentiated. Existence and uniqueness for linear PDEs and the covariant derivative on manifolds lead from here to general relativity."
 ],
 lean: {
  code: "-- No algebra of differential operators in Mathlib. What exists:\ndef fderiv (𝕜) (f : E → F) (x : E) : E →L[𝕜] F      -- the Fréchet derivative as a bounded linear map\ndef iteratedFDeriv (𝕜) (n : ℕ) (f : E → F) : E → (E [×n]→L[𝕜] F)\ntheorem deriv_add, deriv_mul (Leibniz), deriv_comp (chain rule), ...\n-- the Weyl algebra would be  FreeAlgebra 𝕜 (Fin 2) ⧸ (ideal of  D * x - x * D - 1)",
  notes: [
   "The snippet is a sketch, not a checked declaration: the theorem line lists names without statements and the Weyl-algebra line is a proposal, not Mathlib code.",
   "Mathlib has derivatives (as operators on functions: `deriv` is a function `(ℝ → ℝ) → (ℝ → ℝ)`, total because it returns `0` where `f` is not differentiable; so it is linear only on differentiable functions, and `deriv_add`, `deriv_const_smul` carry `DifferentiableAt` hypotheses, the operator $D$ of this entry living on $C^\\infty(\\R)$ where they hold; $|x|$ and $x-|x|$ are both non-differentiable at $0$ with differentiable sum) but no type of differential operators, no symbol calculus, no ellipticity, and no Weyl algebra; the Laplacian is `InnerProductSpace.laplacianWithin` (notation `Δ[s] f`; harmonic functions are `InnerProductSpace.HarmonicOnNhd`). Existence and uniqueness for ODEs is `ODE_solution_unique` (Grönwall) and the Picard–Lindelöf theorem `IsPicardLindelof.exists_eq_forall_mem_Icc_hasDerivWithinAt` (`Mathlib/Analysis/ODE/PicardLindelof.lean`); the heat and wave equations, Green's functions and elliptic regularity are absent.",
   "The Leibniz rule of this entry is `deriv_mul` and the commutation `[D, x] = 1` is a one-line consequence; the statement that the Weyl algebra has no finite-dimensional representation would go through `LinearMap.trace_mul_comm`, which exists."
  ],
  diff: "The box has axioms on neither side (definitions only), and Mathlib covers the differentiation part of it well while the operator-theoretic part (this entry's definitions box: order, symbol, elliptic/hyperbolic/parabolic, Green's functions) has no counterpart yet. Peetre's theorem, quoted in this entry's comments, is not formalized."
 }
},
ms: {
 featured: ["f:ms:rn", "f:ms:qp"],
 name: "Metric Spaces",
 summary: "A metric space is a topological space whose open sets are generated by a real-valued distance function that is positive definite, symmetric and satisfies the triangle inequality.",
 symbols: "A function symbol $d$ with values in $\\R$.",
 definitions: "Open ball $B(x,r):=\\{y:d(x,y)<r\\}$; the topology $\\tau$ has the balls as a basis; Cauchy sequence; convergence; completeness (every Cauchy sequence converges); bounded, diameter; isometry; uniformly continuous and Lipschitz maps; completion.",
 axioms: [
  "$d(x,y)=0\\Leftrightarrow x=y$",
  "$d(x,y)\\le d(x,z)+d(y,z)$",
  "$\\tau$ is the topology generated by the open balls $B(x,r):=\\{y:d(x,y)<r\\}$"
 ],
 theorems: [
  "$d(x,y)\\ge0$ and $d(x,y)=d(y,x)$: put $y=x$, then $z=x$, in the triangle axiom; so the usual four axioms follow from these two.",
  "$|d(x,z)-d(y,z)|\\le d(x,y)$: the distance to a point is $1$-Lipschitz.",
  "Open balls are open and the topology is Hausdorff and first countable.",
  "Limits are unique.",
  "A map is continuous iff it preserves convergent sequences.",
  "Compact iff complete and totally bounded.",
  "Closed subsets of complete spaces are complete.",
  "Every metric space has a completion, unique up to isometry.",
  "Baire category theorem.",
  "Banach's contraction principle."
 ],
 comments: [
  "Two parents: [[top]], since the balls generate a Hausdorff, first-countable, paracompact topology, and [[rr]], since $d$ takes real values. Not every topological space is metrizable (Urysohn, Nagata–Smirnov give the criteria).",
  "Every metric space has a unique completion; $\\R$ itself is the completion of $\\Q$ ([[rr]]). Completeness is the notion that leads on to [[bs]]."
 ],
 modelcomments: [
  "Models: $\\R^n$ with the Euclidean distance; any set with the discrete metric; function spaces with the sup metric; the $p$-adic numbers; graphs with path length."
 ],
 lean: {
  code: "class PseudoMetricSpace (α : Type u) extends Dist α where\n  dist_self : ∀ x : α, dist x x = 0\n  dist_comm : ∀ x y : α, dist x y = dist y x\n  dist_triangle : ∀ x y z : α, dist x z ≤ dist x y + dist y z\n  edist : α → α → ℝ≥0∞ := fun x y => ENNReal.ofReal (dist x y)\n  toUniformSpace : UniformSpace α := .ofDist dist dist_self dist_comm dist_triangle\n  uniformity_dist : 𝓤 α = ⨅ ε > 0, 𝓟 { p | dist p.1 p.2 < ε } := by intros; rfl\n  toBornology : Bornology α := ...\nclass MetricSpace (α : Type u) extends PseudoMetricSpace α where\n  eq_of_dist_eq_zero : ∀ {x y : α}, dist x y = 0 → x = y",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for an omitted default field.",
   "Mathlib's metric space is a pseudometric (this entry's axioms minus $d(x,y)=0 \\Rightarrow x=y$, with `dist_self`, symmetry and the triangle inequality all as fields) plus the one axiom `eq_of_dist_eq_zero`; non-negativity is the theorem `dist_nonneg`. The fourth axiom of this entry, that the topology is the one generated by the balls, is present in the same form: `PseudoMetricSpace` carries the uniform structure and hence the topology as *data* (`toUniformSpace`, with a default built from `dist`) together with the proof `uniformity_dist` that they agree, so that a normed space can supply its own topology and still be a metric space without a diamond. `edist` (extended distance in `ℝ≥0∞`) and `Bornology` are further defaulted data.",
   "Key theorems: `dist_nonneg`, `abs_dist_sub_le`, `Metric.isOpen_ball`, `tendsto_nhds_unique` (Hausdorff), `Metric.continuous_iff`, `isCompact_iff_isSeqCompact`, `Metric.complete_of_cauchySeq_tendsto`, `IsCompact.totallyBounded`, the completion `UniformSpace.Completion` with `UniformSpace.Completion.instMetricSpace`, Baire `BaireSpace` instance for complete metric spaces (`dense_iInter_of_isOpen`), Banach's fixed point `ContractingWith.exists_fixedPoint`."
  ],
  diff: "Mathlib keeps four distance axioms where the atlas keeps two (this atlas derives non-negativity and symmetry from `d(x,y)=0 ⟺ x=y` and one triangle inequality); it also inserts `PseudoMetricSpace` and, below it, `UniformSpace` and `EMetricSpace`, which the atlas judged engineering. Both make the compatibility of metric and topology an explicit axiom, and both for the same reason: so that a space can be a metric space and a normed space without two competing topologies."
 }
},
nvs: {
 featured: [
  "f:nvs:rn",
  "f:nvs:c01",
  "f:nvs:lp"
 ],
 name: "Normed Vector Spaces",
 summary: "A normed vector space is a real or complex vector space with a norm, a length function that is positive, homogeneous and subadditive; the norm defines a metric, so it is also a metric space.",
 symbols: "A function symbol $\\|\\cdot\\|$ with values in $\\R$ (over $F=\\R$ or $\\C$).",
 definitions: "Induced metric $d(u,v):=\\|u\\ominus v\\|$; unit ball; bounded set; bounded linear operator and operator norm $\\|T\\|:=\\sup_{\\|v\\|\\le1}\\|Tv\\|$; continuous dual space $V^*$; equivalent norms ($c\\|v\\|\\le\\|v\\|'\\le C\\|v\\|$); the $p$-norms on $F^n$; Schauder basis.",
 axioms: [
  "$\\|v\\|\\ge0$, and $\\|v\\|=0\\Leftrightarrow v=\\mathbf0$",
  "$\\|\\lambda v\\|=|\\lambda|\\,\\|v\\|$",
  "$\\|u\\oplus v\\|\\le\\|u\\|+\\|v\\|$",
  "$d(u,v):=\\|u\\ominus v\\|$ is the metric of the parent metric space"
 ],
 theorems: [
  "$\\big|\\|u\\|-\\|v\\|\\big|\\le\\|u\\ominus v\\|$: the norm is continuous.",
  "Addition and scalar multiplication are continuous, so a normed space is a topological vector space.",
  "A linear map is continuous iff it is bounded, and then $\\|ST\\|\\le\\|S\\|\\,\\|T\\|$.",
  "The bounded operators $V\\to V$ form a normed algebra under composition (maps $V\\to W$ form only a normed space).",
  "In finite dimension all norms are equivalent, every linear map is continuous, every subspace is closed, and the space is complete.",
  "Riesz: the closed unit ball $\\{v:\\|v\\|\\le1\\}$ is compact iff the dimension is finite.",
  "Hahn--Banach: a bounded functional on a subspace extends to the whole space with the same norm; so $V^*$ separates points and $\\|v\\|=\\sup_{\\|f\\|\\le1}|f(v)|$.",
  "Every normed space has a completion, which is a Banach space ([[bs]]).",
  "The completion is unique up to isometric isomorphism."
 ],
 comments: [
  "Two parents, as for [[ms]] and [[bs]] before: [[vs]] for the linear structure and [[ms]] for the metric, tied together by the axiom that the metric is the one the norm induces. Completeness is deliberately not assumed here; it is the single axiom that [[bs]] adds, the same axiom that turns an inner product space into a Hilbert space.",
  "The scalars are a normed field, here $\\R$ or $\\C$ with the absolute value: the homogeneity axiom $\\|\\lambda v\\|=|\\lambda|\\,\\|v\\|$ needs $|\\lambda|$, so the field must carry a norm of its own, and this is the one assumption that is not visible in the two arrows (the field of [[vs]] is arbitrary, the metric of [[ms]] is on the vectors). Mathlib makes it explicit: `NormedSpace 𝕜 E` is over a `NormedField 𝕜`, and the box is split into `NormedAddCommGroup` (norm on the group) and `NormedSpace` (homogeneity over the normed field), with `CompleteSpace` as a separate mixin; the atlas keeps one box for the normed space and one for the complete case. Normed spaces over the $p$-adic numbers $\\Q_p$ satisfy the same axioms with $|\\lambda|_p$ in place of $|\\lambda|$ and are models of Mathlib's class, but not of this box as drawn, whose scalars are fixed to $\\R$ or $\\C$ (the theorems above, Riesz and Hahn--Banach among them, are stated for those).",
  "Seminorms (drop $\\|v\\|=0\\imp v=\\mathbf0$) give locally convex spaces; quasi-norms and $p$-norms for $p<1$ drop the triangle inequality."
 ],
 modelcomments: [
  "Models: $\\R^n$ and $\\C^n$ with any norm; $C[0,1]$ with the sup norm; $\\ell^p$ and $L^p$; the polynomials with the sup norm on $[0,1]$ (not complete); the finitely supported sequences with the $\\ell^2$ norm (not complete)."
 ],
 lean: {
  code: "class NormedAddCommGroup (E : Type u) extends Norm E, AddCommGroup E, MetricSpace E where\n  dist_eq : ∀ x y, dist x y = ‖x - y‖\nclass NormedSpace (𝕜 : Type u) (E : Type v) [NormedField 𝕜] [SeminormedAddCommGroup E] extends Module 𝕜 E where\n  norm_smul_le : ∀ (a : 𝕜) (b : E), ‖a • b‖ ≤ ‖a‖ * ‖b‖",
  notes: [
   "Two classes where the atlas has one box: `NormedAddCommGroup` puts the norm on the additive group and, exactly as in this entry's last axiom, extends `MetricSpace` with the field `dist_eq` tying the metric to the norm; `NormedSpace 𝕜 E` then adds the module structure over a normed field `𝕜` and homogeneity, stated as an inequality (`norm_smul_le`) from which equality `norm_smul` follows. The seminormed versions (`SeminormedAddCommGroup`, drop `‖x‖ = 0 → x = 0`) come first in the hierarchy. Bounded operators are `E →L[𝕜] F` (`ContinuousLinearMap`) with the operator norm `ContinuousLinearMap.opNorm`, the dual is `NormedSpace.Dual 𝕜 E`.",
   "Theorems: `norm_sub_norm_le`, `continuous_norm`, `LinearMap.continuous_of_finiteDimensional`, `isBoundedLinearMap_iff` and `MonoidHomClass.continuous_of_bound`, Hahn–Banach `exists_extension_norm_eq`, Riesz's lemma `riesz_lemma` and `FiniteDimensional.of_isCompact_closedBall`, the completion `UniformSpace.Completion` with its normed space instance."
  ],
  diff: "Mathlib's split into group-level and module-level norms lets one theory serve normed abelian groups (`ℤ`, `ℤ/n` with the trivial norm, `L^p` as groups) that the atlas does not consider; homogeneity is an inequality there and an equation here. Completeness is a separate mixin `CompleteSpace`, in agreement with the tree, which adds it on a single arrow; and the scalar field is any `NormedField`, not only `ℝ` or `ℂ`."
 }
},
ips: {
 featured: [
  "f:ips:cn",
  "f:ips:l2",
  "f:ips:poly"
 ],
 name: "Inner Product Spaces",
 summary: "An inner product space is a normed vector space whose norm comes from an inner product, a positive definite Hermitian (or symmetric) form; angles and orthogonality become available.",
 symbols: "A function symbol $\\langle\\cdot,\\cdot\\rangle$ with values in $F$ ($\\R$ or $\\C$).",
 definitions: "Orthogonality $u\\perp v:\\equiv\\langle u,v\\rangle=0$; orthogonal complement $W^\\perp$; orthonormal set and orthonormal basis; Gram--Schmidt; angle $\\cos\\theta:=\\langle u,v\\rangle/\\|u\\|\\|v\\|$ over $\\R$; adjoint $T^*$ with $\\langle Tu,v\\rangle=\\langle u,T^*v\\rangle$ (when it exists); self-adjoint, unitary, normal operators.",
 axioms: [
  "$\\langle u,v\\rangle=\\overline{\\langle v,u\\rangle}$",
  "$\\langle u,\\lambda v\\oplus\\mu w\\rangle=\\lambda\\langle u,v\\rangle+\\mu\\langle u,w\\rangle$",
  "$\\langle v,v\\rangle>0$ for $v\\ne\\mathbf0$",
  "$\\|v\\|=\\sqrt{\\langle v,v\\rangle}$ is the norm of the parent normed space"
 ],
 theorems: [
  "Cauchy--Schwarz $|\\langle u,v\\rangle|\\le\\|u\\|\\,\\|v\\|$, with equality iff $u,v$ are dependent; hence $\\sqrt{\\langle v,v\\rangle}$ satisfies the triangle inequality and is indeed a norm.",
  "Parallelogram law $\\|u+v\\|^2+\\|u-v\\|^2=2\\|u\\|^2+2\\|v\\|^2$, and conversely (Jordan--von Neumann): a norm satisfying it comes from an inner product, recovered by polarization $\\langle u,v\\rangle=\\frac14\\sum_k i^{-k}\\|u+i^kv\\|^2$; So the inner product is determined by the norm and [[hs]] can also be reached from [[bs]].",
  "Pythagoras: $u\\perp v\\imp\\|u+v\\|^2=\\|u\\|^2+\\|v\\|^2$.",
  "Bessel's inequality $\\sum|\\langle e_i,v\\rangle|^2\\le\\|v\\|^2$ for orthonormal $e_i$.",
  "Every finite-dimensional inner product space has an orthonormal basis (Gram--Schmidt) and is isometric to $F^n$ with the standard product.",
  "$V=W\\oplus W^\\perp$ for finite-dimensional $W$.",
  "Riesz representation and the projection theorem need completeness and are theorems of [[hs]], not of this box: the set $W^\\perp$ exists in any inner product space, but in an incomplete space a closed subspace $W$ may fail to satisfy $V=W\\oplus W^\\perp$, so there need be no orthogonal projection onto $W$."
 ],
 comments: [
  "Parent [[nvs]]; the arrow adds the inner product and the axiom tying it to the norm. Completeness is the one axiom added by [[hs]], the same as on the arrow from [[nvs]] to [[bs]]; the two routes to [[hs]] (via this box or via [[bs]] with the parallelogram law) commute.",
  "Mathlib: \"InnerProductSpace 𝕜 E\" extends \"NormedSpace\" with the same three axioms and the norm identity; conjugate-linear in the first argument, as here.",
  "Indefinite forms (Minkowski space, signature $(1,3)$) drop positivity and give pseudo-Euclidean spaces; the Lorentz group is their symmetry group."
 ],
 modelcomments: [
  "Models: $\\R^n$ and $\\C^n$ with the standard products; $\\ell^2$ and $L^2$; the polynomials on $[0,1]$ with $\\langle f,g\\rangle=\\int_0^1\\bar f g$ (conjugate-linear in the first argument, as in the axioms; not complete); $C[0,1]$ with the same product (not complete)."
 ],
 lean: {
  code: "class InnerProductSpace (𝕜 : Type u) (E : Type v) [RCLike 𝕜] [SeminormedAddCommGroup E] extends NormedSpace 𝕜 E, Inner 𝕜 E where\n  norm_sq_eq_inner : ∀ x : E, ‖x‖ ^ 2 = re (inner x x)\n  conj_symm : ∀ x y, conj (inner y x) = inner x y\n  add_left : ∀ x y z, inner (x + y) z = inner x z + inner y z\n  smul_left : ∀ x y r, inner (r • x) y = conj r * inner x y\n-- the converse construction from a norm satisfying the parallelogram law:\ndef InnerProductSpace.ofNorm (𝕜 E) [NormedSpace 𝕜 E] (h : ∀ x y : E, ‖x + y‖ * ‖x + y‖ + ‖x - y‖ * ‖x - y‖ = 2 * (‖x‖ * ‖x‖ + ‖y‖ * ‖y‖)) : InnerProductSpace 𝕜 E",
  notes: [
   "The four axioms of this entry appear in the same order: the norm identity, conjugate symmetry, additivity and homogeneity in one argument (conjugate-linear in the first, as here), with positivity supplied by the norm. The scalars are `RCLike 𝕜`, a class satisfied by `ℝ` and `ℂ` only, which is how Mathlib says \"over ℝ or ℂ\". The Jordan–von Neumann converse of this entry's theorems is `InnerProductSpace.ofNorm` (`Mathlib/Analysis/InnerProductSpace/OfNorm.lean`), with the polarization identity `inner_eq_sum_norm_sq_div_four`.",
   "Theorems: Cauchy–Schwarz `norm_inner_le_norm`, `abs_real_inner_le_norm`, the parallelogram law `parallelogram_law_with_norm`, Pythagoras `norm_add_sq_eq_norm_sq_add_norm_sq_iff_real_inner_eq_zero`, Bessel `Orthonormal.sum_inner_products_le`, Gram–Schmidt `InnerProductSpace.gramSchmidt`, orthonormal bases `OrthonormalBasis` in finite dimension; the projection theorem and Riesz representation are stated for complete spaces (`Submodule.orthogonalProjectionOnto` needs `CompleteSpace K`), exactly this entry's caveat."
  ],
  diff: "Mathlib takes the inner product as data alongside the norm, with the norm identity as an axiom, rather than defining the norm from the inner product; this is again data-with-defaults, and it is why `InnerProductSpace` extends `NormedSpace` rather than building it. Its positivity axiom is hidden in the norm identity plus `‖x‖ = 0 → x = 0`. Otherwise the two definitions and the route from `Banach Spaces` by the parallelogram law agree."
 }
},
bs: {
 featured: ["f:bs:lp", "f:bs:c01"],
 name: "Banach Spaces",
 summary: "A Banach space is a normed vector space that is complete: every Cauchy sequence converges.",
 symbols: "None new.",
 definitions: "Induced metric $d(u,v):=\\|u\\ominus v\\|$; unit ball; bounded linear operator and operator norm $\\|T\\|:=\\sup_{\\|v\\|\\le1}\\|Tv\\|$; dual space $V^*$ of bounded linear functionals; weak topology; Schauder basis; $\\ell^p$ and $L^p$ norms.",
 axioms: [
  "Completeness: every Cauchy sequence for $d(u,v)=\\|u\\ominus v\\|$ converges."
 ],
 theorems: [
  "$\\big|\\|u\\|-\\|v\\|\\big|\\le\\|u\\ominus v\\|$: the norm is continuous.",
  "A linear map is continuous iff bounded, and $\\|ST\\|\\le\\|S\\|\\,\\|T\\|$.",
  "Hahn–Banach: bounded functionals on subspaces extend with the same norm, so $V^*$ separates points.",
  "Open mapping, closed graph and uniform boundedness (Banach–Steinhaus) theorems, all from Baire.",
  "In finite dimension all norms are equivalent and every subspace is closed.",
  "Riesz: the closed unit ball is compact iff the dimension is finite.",
  "$\\ell^p$, $L^p$ ($1\\le p\\le\\infty$) and $C(K)$ are complete (Riesz–Fischer); $(L^p)^*=L^q$ isometrically for $1/p+1/q=1$ and $1<p<\\infty$, and also for $p=1$ ($q=\\infty$) when the measure is $\\sigma$-finite.",
  "The canonical map of a normed space into its double dual is an isometry."
 ],
 comments: [
  "Two parents: [[vs]] for the linear structure and [[ms]] for the metric and its completeness. The norm axioms make $d$ a translation-invariant metric homogeneous under scaling.",
  "Finite-dimensional normed spaces are automatically complete and all norms on them are equivalent, so the box only becomes interesting in infinite dimension: $\\ell^p$, $L^p(\\mu)$ ([[mea]]), $C(K)$, spaces of operators.",
  "Not every Banach space has a Schauder basis (Enflo 1973), and $V^{**}\\ne V$ in general.",
  "A Banach space is a [[hs]] iff the parallelogram law $\\|u+v\\|^2+\\|u-v\\|^2=2\\|u\\|^2+2\\|v\\|^2$ holds (Jordan and von Neumann 1935)."
 ],
 lean: {
  code: "-- No BanachSpace class. A Banach space is\n--   [NormedAddCommGroup E] [NormedSpace 𝕜 E] [CompleteSpace E]\nclass CompleteSpace (α : Type u) [UniformSpace α] : Prop where\n  complete : ∀ {f : Filter α}, Cauchy f → ∃ x, f ≤ 𝓝 x",
  notes: [
   "Completeness is the mixin `CompleteSpace`, stated for uniform spaces with Cauchy *filters* (`cauchySeq_tendsto_of_complete` gives the sequence form of this entry's axiom), and a Banach space is the conjunction of instances, never a class. This is precisely this entry's single added axiom, and Mathlib's design likewise separates [[nvs]] from this box. Bounded operators `E →L[𝕜] F` between Banach spaces form a Banach space (`ContinuousLinearMap.completeSpace`).",
   "Key theorems: Hahn–Banach `exists_extension_norm_eq`, `exists_dual_vector`; open mapping `ContinuousLinearMap.isOpenMap` and Banach's inverse `ContinuousLinearEquiv.ofBijective`, closed graph `LinearMap.continuous_of_isClosed_graph`, uniform boundedness `banach_steinhaus`; Riesz `FiniteDimensional.of_isCompact_closedBall`; completeness of `ℓ^p` and `L^p` as `lp.completeSpace` and `MeasureTheory.Lp.instCompleteSpace` and `MeasureTheory.Lp.instCompleteSpace`; the dual of `L^p` is not in Mathlib (only `L^2`, through `InnerProductSpace.toDual`)."
  ],
  diff: "No class: Mathlib never names Banach spaces, and states every theorem with the three instances. The completeness axiom is about filters, not sequences; for metric spaces the two agree (`Metric.complete_of_cauchySeq_tendsto`). Otherwise the content coincides."
 }
},
hs: {
 featured: ["f:hs:l2", "f:hs:l2r"],
 name: "Hilbert Spaces",
 summary: "A Hilbert space is a complete inner product space; equivalently a Banach space whose norm satisfies the parallelogram law, the inner product being recovered by polarization.",
 symbols: "None new on the route from inner product spaces; on the route from Banach spaces, the function symbol $\\langle\\cdot,\\cdot\\rangle$.",
 definitions: "Orthogonality $\\langle u,v\\rangle=0$; orthonormal basis; orthogonal complement $W^\\perp$ and projection; adjoint $T^*$ with $\\langle Tu,v\\rangle=\\langle u,T^*v\\rangle$; self-adjoint, unitary, normal operators; spectrum; separable (countable orthonormal basis).",
 axioms: [
  "From inner product spaces: completeness, every Cauchy sequence converges.",
  "From Banach spaces: the parallelogram law $\\|u+v\\|^2+\\|u-v\\|^2=2\\|u\\|^2+2\\|v\\|^2$, with $\\langle\\cdot,\\cdot\\rangle$ defined by polarization. Either route gives the same theory (Jordan--von Neumann)."
 ],
 theorems: [
  "Cauchy–Schwarz $|\\langle u,v\\rangle|\\le\\|u\\|\\,\\|v\\|$, so $\\|\\cdot\\|$ is a norm.",
  "Parallelogram law, Pythagoras, and polarization (the inner product is recovered from the norm).",
  "Projection theorem: for a closed subspace $W$, $H=W\\oplus W^\\perp$ and every $v$ has a nearest point in $W$.",
  "Riesz representation: every bounded functional is $v\\mapsto\\langle u,v\\rangle$ for a unique $u$; the map $u\\mapsto\\langle u,\\cdot\\rangle$ is an isometric bijection $H\\to H^*$, linear over $\\R$ and conjugate-linear over $\\C$ (with the inner product linear in the second argument, as here), and adjoints exist.",
  "Every Hilbert space has an orthonormal basis.",
  "Bessel's inequality and Parseval's identity $\\|v\\|^2=\\sum|\\langle e_i,v\\rangle|^2$.",
  "Separable infinite-dimensional Hilbert spaces over a fixed field $F$ ($\\R$ or $\\C$) are all isometrically isomorphic to $\\ell^2(F)$; the finite-dimensional ones, separable too, are the $F^n$.",
  "Spectral theorem for bounded self-adjoint operators.",
  "Stone: strongly continuous unitary one-parameter groups are $e^{itA}$ for a self-adjoint $A$.",
  "Lax--Milgram: a bounded coercive bilinear form induces an isomorphism of the space with its dual.",
  "Von Neumann's mean ergodic theorem: the Birkhoff averages of a contraction converge to the projection onto its fixed vectors.",
  "Rayleigh: a unit vector maximizing $\\langle Tv,v\\rangle$ for a symmetric $T$ is an eigenvector."
 ],
 comments: [
  "Quantum theory: pure states are unit vectors up to a phase (rays) in a separable complex Hilbert space, mixed states are density operators, observables are self-adjoint operators ([[lo]]), symmetries are unitaries, and time evolution is a one-parameter unitary group with a self-adjoint generator (Stone 1932). The canonical commutation relation of [[do]] forces infinite dimension."
 ],
 modelcomments: [
  "Finite-dimensional cases: [[rn]] with the dot product and [[cn]] with the Hermitian product. Infinite-dimensional models: $\\ell^2$, $L^2(\\mu)$, Sobolev spaces, Fock space. Fourier series are the orthonormal basis $e^{inx}/\\sqrt{2\\pi}$ of $L^2(S^1)$, so every square-integrable periodic function is the $L^2$-limit of its Fourier series (Riesz--Fischer), and the Fourier transform is a unitary operator of $L^2(\\R)$ (Plancherel), a model of [[lo]]."
 ],
 lean: {
  code: "-- No HilbertSpace class. A Hilbert space is\n--   [NormedAddCommGroup E] [InnerProductSpace 𝕜 E] [CompleteSpace E]\n-- with the theorems that need completeness stated under [CompleteSpace E]:\ntheorem exists_norm_eq_iInf_of_complete_convex ...          -- nearest point\ndef orthogonalProjection (K : Submodule 𝕜 E) [HasOrthogonalProjection K] : E →L[𝕜] K\ndef InnerProductSpace.toDual (𝕜 E) [CompleteSpace E] : E ≃ₗᵢ⋆[𝕜] NormedSpace.Dual 𝕜 E   -- Riesz representation",
  notes: [
   "The snippet is a sketch, not a checked declaration: an ellipsis stands for an omitted statement.",
   "As for Banach spaces, a conjunction of instances. The projection theorem is `Submodule.orthogonalProjectionOnto` (for complete subspaces, `HasOrthogonalProjection`), Riesz representation is `InnerProductSpace.toDual`, adjoints `ContinuousLinearMap.adjoint`, orthonormal bases `HilbertBasis` with Parseval `HilbertBasis.tsum_inner_mul_inner`? (`HilbertBasis.repr`), every Hilbert space has one (`exists_hilbertBasis`), and separable infinite-dimensional Hilbert spaces are `ℓ²` (`HilbertBasis.repr : E ≃ₗᵢ[𝕜] ℓ²(ι, 𝕜)`). The spectral theorem for compact self-adjoint operators and the continuous functional calculus for normal operators (`ContinuousFunctionalCalculus`, in the C*-algebra library) are present; Stone's theorem is not.",
   "Instances: `EuclideanSpace 𝕜 (Fin n)`, `lp (fun _ => 𝕜) 2` (that is `ℓ²`), `MeasureTheory.Lp 𝕜 2 μ` (`L²`), and `PiLp 2`."
  ],
  diff: "No class, and the two routes of this entry (inner product plus completeness, or Banach plus the parallelogram law) are both available as `InnerProductSpace` + `CompleteSpace` and `InnerProductSpace.ofNorm`; the atlas draws both arrows, Mathlib uses the first and provides the second as a construction. Otherwise the same mathematics, with the theorems of this entry under the hypothesis `[CompleteSpace E]` rather than under a box."
 }
},
al: {
 featured: ["m:O", "f:al:cross", "f:al:jord"],
 name: "Algebras",
 summary: "An algebra over a commutative ring $R$ (over a field in the classical case) is an $R$-module with a bilinear product $A\\times A\\to A$: $(x+y)z=xz+yz$, $x(y+z)=xy+xz$ and $(ax)(by)=(ab)(xy)$. Nothing else is assumed, neither associativity nor an identity. This is the common ancestor of the associative algebras (matrices, polynomials), the Lie algebras (brackets) and the alternative algebras (the octonions).",
 symbols: "A binary product on the vector sort, written $xy$; in the special cases also $[x,y]$, $x\\circ y$ or $x\\times y$.",
 definitions: "Associative: $(xy)z=x(yz)$. Unital: an identity $1$. Commutative: $xy=yx$. Alternative: $x(xy)=(xx)y$ and $(yx)x=y(xx)$. Jordan: commutative with $(xy)(xx)=x(y(xx))$. Division algebra: left and right multiplication by any nonzero element are bijective. Normed algebra over $\\R$: a norm with $\\|xy\\|\\le\\|x\\|\\,\\|y\\|$ (submultiplicative); the stronger multiplicative condition $\\|xy\\|=\\|x\\|\\,\\|y\\|$ is the one in Hurwitz's theorem below. Structure constants: $e_ie_j=c_{ij}^{\\,k}e_k$ in a basis, $n^3$ scalars for an $n$-dimensional algebra. Subalgebra, ideal, quotient, homomorphism, derivation; the left and right multiplications $L_x\\colon y\\mapsto xy$ and $R_x$ (always linear); nucleus (the elements that associate with everything) and center. The commutator $[x,y]=xy-yx$ and the anticommutator $x\\circ y=\\tfrac12(xy+yx)$ of any algebra.",
 axioms: [
  "The module axioms, inherited from [[modu]], with the scalar ring $R$ commutative",
  "$(x+y)z=xz+yz$ and $x(y+z)=xy+xz$",
  "$(ax)y=a(xy)=x(ay)$ for every scalar $a$"
 ],
 theorems: [
  "A finite-dimensional algebra is determined by its $n^3$ structure constants, and the bilinear products on a fixed $n$-dimensional space form the space $\\mathrm{Hom}(V\\otimes V,V)$ of dimension $n^3$; associativity, the Jacobi identity and the other named conditions are polynomial equations in the constants, so each special class is an algebraic variety inside this space.",
  "Every associative algebra gives a Lie algebra by the commutator $[x,y]=xy-yx$ and, when $2$ is invertible in the scalars, a Jordan algebra by the anticommutator $\\tfrac12(xy+yx)$; conversely every Lie algebra over a field (more generally, one that is free as a module) embeds in an associative one (Poincaré--Birkhoff--Witt, through its universal enveloping algebra), so over a field the Lie algebras are exactly the subalgebras of commutator algebras.",
  "Hurwitz (1898): the unital real algebras with a multiplicative norm coming from an inner product, $\\|xy\\|=\\|x\\|\\,\\|y\\|$ (the normed division algebras), are $\\R$, $\\C$, $\\Hq$ and $\\Oc$, of dimensions $1,2,4,8$; Urbanik and Wright (1960) remove the inner-product hypothesis, and without a unit there are further absolute valued algebras. Frobenius: the associative finite-dimensional real division algebras are $\\R$, $\\C$, $\\Hq$. Zorn: the alternative ones are $\\R$, $\\C$, $\\Hq$, $\\Oc$. Bott--Milnor and Kervaire (1958): every finite-dimensional real division algebra, associative or not, has dimension $1$, $2$, $4$ or $8$ (a theorem of topology, equivalent to the parallelizability of $S^0,S^1,S^3,S^7$ and of no other sphere).",
  "Over a field, a finite-dimensional algebra without zero divisors is a division algebra: left multiplication by $x\\ne0$ is injective, hence bijective, and likewise on the right.",
  "Artin: in an alternative algebra the subalgebra generated by any two elements is associative; the octonions are therefore associative two elements at a time, which is what makes $\\Oc$ a division algebra with a multiplicative norm.",
  "Already in dimension two the algebras over $\\C$ come in continuous families (the $n^3$ structure constants have more parameters than the $n^2$-dimensional group of base changes can absorb): with basis $e,f$ and $e^2=e$, $ef=tf$, $fe=f^2=0$, the element $e$ is the only nonzero idempotent and the square-zero elements are the multiples of $f$, so an isomorphism must fix $e$ and scale $f$, and $t$ is an isomorphism invariant. The complete list of two-dimensional algebras over an algebraically closed field is known (Ahmed, Bekbaev and Rakhimov), a finite number of families with parameters; in higher dimension the varieties of structure constants are studied up to the action of $GL_n$, and the classification is complete only for small $n$ or for special classes such as the semisimple associative algebras."
 ],
 comments: [
  "One parent, [[modu]]: the arrow adds a bilinear product and nothing else, which is what makes this the broad box. The specializations are explicit children: [[aa]] adds $(xy)z=x(yz)$, [[la]] adds $xx=0$ and the Jacobi identity, and the dashed [[oo]] fixes the scalars to $\\R$, the dimension to $8$ and adds a multiplicative norm. The quaternions [[hh]] are associative and sit under [[aa]] in the model tree, although their box is reached through [[dr]] and [[cc]].",
  "The word algebra is used with several conventions: associative; associative and unital; in algebraic geometry commutative and unital. This tree takes the bilinear-product definition, the one under which Lie algebras and octonions are algebras, and states the extra assumptions on the arrows.",
  "The commutator and the anticommutator are the antisymmetric and symmetric parts of a product; quantum mechanics uses both, the commutator for the Heisenberg relation $[x,p]=i\\hbar$ and the Jordan product for observables, and the Lie and Jordan algebras are the two families this split produces."
 ],
 modelcomments: [
  "Models: every associative algebra ($M_n(F)$, $F[x]$, $\\C$ and $\\Hq$ over $\\R$), every Lie algebra ($\\R^3$ with the cross product, the Heisenberg algebra), the octonions $\\Oc$, the Jordan algebra of symmetric matrices under $x\\circ y=\\tfrac12(xy+yx)$, and the zero algebra (all products $0$) on any module. On an $n$-dimensional space there are as many algebras as there are choices of $n^3$ structure constants."
 ],
 lean: {
  code: "/-- an algebra in the broad sense: a module with a bilinear product, no further axioms -/\nvariable (R A : Type*) [CommRing R] [NonUnitalNonAssocRing A] [Module R A]\n  [IsScalarTower R A A] [SMulCommClass R A A]\n-- NonUnitalNonAssocRing A : an additive group with a product distributing over +\n-- IsScalarTower R A A     : (r • x) * y = r • (x * y)\n-- SMulCommClass R A A     : x * (r • y) = r • (x * y)",
  notes: [
   "Mathlib has no single class for this box: the carrier is a `NonUnitalNonAssocRing` (an additive group with a product that distributes over addition, no associativity and no `1`) together with a `Module R A` and the two compatibility classes `IsScalarTower R A A` and `SMulCommClass R A A`, whose content is the lemmas `smul_mul_assoc` and `mul_smul_comm`. Homomorphisms are `NonUnitalAlgHom` and subalgebras `NonUnitalSubalgebra`; `Unitization R A` adjoins an identity. The one-word class `Algebra R A` is the associative unital case, [[aa]].",
   "The cross product on `Fin 3 -> R` is `crossProduct`, with `cross_self` and `jacobi_cross` (and the Leibniz form `leibniz_cross`), so `Fin 3 -> R` with the cross product is a model of this box that is a Lie algebra; `LieRing.ofAssociativeRing` and `LieAlgebra.ofAssociativeAlgebra` are the commutator construction. `Quaternion R` and `CliffordAlgebra Q` are associative models; the octonions are not in Mathlib, and neither are the theorems of Hurwitz, Frobenius, Zorn and Bott-Milnor-Kervaire."
  ],
  diff: "Mathlib keeps the broad notion as a conjunction of four classes rather than a structure of its own, and reserves the word `Algebra` for the associative unital case. This entry is that conjunction, with the named special cases as children."
 }
},
aa: {
 featured: ["f:aa:mn", "f:aa:fx"],
 name: "Associative Algebras",
 summary: "An associative algebra is an [[al]] whose product is associative, $(xy)z=x(yz)$. With an identity it is a ring that is also a module, the two structures compatible; this unital case is what the bare word algebra means in most of algebra and in Mathlib, and all the examples of this box (matrices, polynomials, group algebras, the quaternions) have an identity.",
 symbols: "None new: the product of [[al]]. In the unital case the identity $1$.",
 definitions: "Unital: an identity element $1$ (every associative algebra embeds in a unital one by adjoining $1$ to $R\\oplus A$, so nothing is lost by assuming it, and the theorems below do). Commutative; dimension; subalgebra, ideal, quotient; homomorphism; center; division algebra (every nonzero element invertible); structure constants $e_ie_j=c_{ij}^{\\,k}e_k$; group algebra $F[G]$; polynomial algebra $F[x]$; matrix algebra $M_n(F)$; endomorphism algebra $\\mathrm{End}(V)$.",
 axioms: [
  "$(xy)z=x(yz)$ (on top of the bilinear product of [[al]]); with an identity $1$ the vector sort is a ring under $\\oplus$ and the product"
 ],
 theorems: [
  "Regular representation: every finite-dimensional algebra embeds in $M_n(F)$ by $a\\mapsto(x\\mapsto ax)$.",
  "Cayley–Hamilton holds in $M_n(F)$.",
  "$F[x]$ is a principal ideal domain (Euclidean division), so every ideal is $(p(x))$ and $F[x]/(p)$ is a field iff $p$ is irreducible.",
  "Wedderburn–Artin: a finite-dimensional semisimple algebra is a product of matrix algebras over division algebras.",
  "Maschke: $F[G]$ is semisimple when $\\mathrm{char}\\,F\\nmid|G|$.",
  "Frobenius: the finite-dimensional real division algebras are $\\R$, $\\C$, $\\Hq$.",
  "Over an algebraically closed field the only one is $F$ itself."
 ],
 comments: [
  "One parent, [[al]]: the arrow adds associativity, and the unital case is then \"a module that is also a ring\" (over a field, a vector space that is also a ring), which is how the box was defined before [[al]] was broadened to any bilinear product.",
  "Dropping associativity returns to [[al]], where [[la]] (brackets) and [[oo]] (alternative) live; adding a norm and completeness gives Banach algebras, whose $C^*$ case models quantum observables.",
  "$\\mathrm{End}(V)$ from [[lo]] is the universal example: every finite-dimensional algebra embeds in some $M_n(F)$ by acting on itself. Clifford and exterior algebras lead toward [[ts]]."
 ],
 modelcomments: [
  "Wedderburn–Artin: a finite-dimensional semisimple algebra is a product of matrix algebras over division algebras. Over $\\R$ the finite-dimensional division algebras are $\\R,\\C,\\Hq$ (Frobenius; [[hh]]); over $\\C$ only $\\C$ itself."
 ],
 lean: {
  code: "class Algebra (R : Type u) (A : Type v) [CommSemiring R] [Semiring A] extends SMul R A where\n  algebraMap : R →+* A\n  commutes' : ∀ r x, algebraMap r * x = x * algebraMap r\n  smul_def' : ∀ r x, r • x = algebraMap r * x",
  notes: [
   "mathlib defines an algebra over a commutative (semi)ring `R` as a (semi)ring `A` with a ring homomorphism `algebraMap R A` into its center, and derives the module structure from it. This is equivalent to this entry's ring on the vector sort with a compatible scalar multiplication, and it is the form that makes every ring a `ℤ`-algebra and `R[X]`, `Matrix n n R`, `MonoidAlgebra R G` algebras automatically. Associative and unital, as here; non-associative algebras cannot use `Ring A` (which already contains associativity and `1`) and are expressed, as in [[al]], as `[NonUnitalNonAssocRing A] [Module R A] [IsScalarTower R A A] [SMulCommClass R A A]`, the last two classes being the bilinearity of the product over `R`.",
   "Constructions and theorems: `Algebra.ofModule` (from a bilinear product), `Subalgebra`, `AlgHom` (`A →ₐ[R] B`), `Algebra.TensorProduct`; `K[X]` is a Euclidean domain, hence principal, so `K[X] ⧸ (p)` is a field iff `p` is irreducible (`AdjoinRoot`, `Polynomial.irreducible_iff...`); Cayley--Hamilton `Matrix.aeval_self_charpoly`; Maschke `MonoidAlgebra.Submodule.exists_isCompl`; semisimplicity `IsSemisimpleRing`. Frobenius's classification of the real division algebras is not in mathlib at the time of writing.",
   "Instances: `Matrix (Fin n) (Fin n) K`, `K[X]`, `MonoidAlgebra K G`, `Quaternion ℝ`, `CliffordAlgebra Q`, and `ℂ` as an `ℝ`-algebra (`Complex.instAlgebraOfReal`... the instance `Algebra ℝ ℂ`)."
  ],
  diff: "Mathlib defines `Algebra R A` by a ring homomorphism into the center of a semiring `A` and derives the module structure, so its algebras are unital as well as associative; this entry adds associativity to the bilinear product of [[al]] and treats the identity as a definition. The two agree on the unital case, which is the one every theorem of this entry uses."
 }
},
ts: {
 featured: ["f:ts:end", "f:ts:alt"],
 name: "Tensor Spaces",
 summary: "Tensors are multilinear maps on a vector space and its dual; the tensor spaces $V^{\\otimes p}\\otimes(V^*)^{\\otimes q}$ collect them by type. The box adds no axioms.",
 symbols: "None.",
 definitions: "A tensor of type $(p,q)$ is an element of $V^{\\otimes p}\\otimes(V^*)^{\\otimes q}$, which for finite-dimensional $V$ is the same as a multilinear map $(V^*)^p\\times V^q\\to F$ (in infinite dimension the multilinear maps form a larger space); the tensor product $V\\otimes W$ is the universal target of bilinear maps; components $T^{i_1\\dots i_p}{}_{j_1\\dots j_q}$ in a basis; contraction; symmetric and antisymmetric tensors; the exterior algebra $\\Lambda V$ and determinant; change-of-basis law; metric tensor $g_{ij}$ as a symmetric $(0,2)$-tensor.",
 axioms: [
  "None; everything is definitional over the vector space axioms. The universal property characterizes $V\\otimes W$ up to unique isomorphism."
 ],
 theorems: [
  "Universal property: bilinear maps $V\\times W\\to U$ correspond to linear maps $V\\otimes W\\to U$; $\\dim(V\\otimes W)=\\dim V\\cdot\\dim W$.",
  "$\\otimes$ is associative and commutative up to canonical isomorphism.",
  "For finite-dimensional $V$: $V^*\\otimes W\\cong\\mathrm{Hom}(V,W)$, and type-$(1,1)$ tensors are operators (in infinite dimension the image is the finite-rank maps, which miss the identity).",
  "Contraction is basis independent (the trace).",
  "Change of basis: components with upper indices transform by the inverse matrix, lower ones by the matrix.",
  "The tensor itself is unchanged.",
  "$\\Lambda^kV$ has dimension $\\binom nk$ and $\\Lambda^nV$ is one-dimensional: the determinant is the induced map on it.",
  "$V\\otimes V=\\mathrm{Sym}^2V\\oplus\\Lambda^2V$ in characteristic $\\ne2$."
 ],
 comments: [
  "Type $(1,0)$ tensors are vectors, $(0,1)$ are functionals ([[vs]]), $(1,1)$ are linear operators ([[lo]]) and symmetric positive definite $(0,2)$ tensors are real inner products ([[hs]]); a complex inner product is sesquilinear, not bilinear, so it is not a tensor in this sense.",
  "$\\dim(V\\otimes W)=\\dim V\\cdot\\dim W$, so the state space of a composite quantum system grows exponentially with the number of parts; entanglement is the statement that most vectors of $V\\otimes W$ are not products.",
  "Tensor fields on manifolds are tensors attached smoothly to each point; the metric and curvature tensors of general relativity are of this kind.",
  "$\\otimes$ makes vector spaces a symmetric monoidal category; the Einstein summation convention is bookkeeping for contractions."
 ],
 lean: {
  code: "def TensorProduct (R : Type*) [CommSemiring R] (M N : Type*) [AddCommMonoid M] [AddCommMonoid N]\n    [Module R M] [Module R N] : Type _ :=\n  (addConGen (TensorProduct.Eqv R M N)).Quotient\n-- notation: M ⊗[R] N",
  notes: [
   "The tensor product is constructed, not axiomatized: the free additive monoid on `M × N` modulo the bilinearity relations `TensorProduct.Eqv`, then made an `R`-module. Its universal property is `TensorProduct.lift` (bilinear maps `M →ₗ[R] N →ₗ[R] P` correspond to linear maps `M ⊗[R] N →ₗ[R] P`) with the extensionality lemma `TensorProduct.ext`; associativity `TensorProduct.assoc`, commutativity `TensorProduct.comm`, dimension `Module.finrank_tensorProduct`.",
   "Tensors of higher type: iterated products, `PiTensorProduct` for a family, multilinear maps `MultilinearMap R M N`; `V^* ⊗ W ≅ Hom(V, W)` is `dualTensorHomEquiv`; contraction `contractLeft`. The exterior algebra `ExteriorAlgebra R M` with `ExteriorAlgebra.exteriorPower`, the tensor algebra `TensorAlgebra R M`, the symmetric algebra `SymmetricAlgebra R M`; the determinant `LinearMap.det` is defined through matrices (`Matrix.det`) rather than through the top exterior power. Components with respect to bases: `Module.Basis.tensorProduct`.",
   "Instances: `M ⊗[R] N` for any two modules; `Matrix m n R ≃ (m → R) ⊗ (n → R)` by `matrixEquivTensor`; `A ⊗[R] B` is again an algebra, `Algebra.TensorProduct.instAlgebra`."
  ],
  diff: "Identical construction (quotient of the free module on pairs); Mathlib's tensor product is over a commutative semiring and its determinant is defined through matrices rather than through the top exterior power."
 }
},
rm: {
 featured: ["f:rm:s2", "f:rm:t2"],
 name: "Real Manifolds",
 summary: "A real manifold is a topological space covered by charts into $\\R^n$ whose transition maps are smooth.",
 symbols: "A constant $\\mathcal A$, the atlas: a family of charts $\\varphi_\\alpha:U_\\alpha\\to\\R^n$.",
 definitions: "Chart: a homeomorphism from an open $U_\\alpha\\subseteq M$ onto an open subset of $\\R^n$; transition map $\\varphi_\\beta\\circ\\varphi_\\alpha^{-1}$; smooth map, diffeomorphism; tangent space $T_pM$, tangent bundle; vector field; differential forms; orientation; submanifold; Riemannian metric (a smooth choice of inner product on each $T_pM$).",
 axioms: [
  "$M$ is Hausdorff and second countable",
  "The chart domains cover $M$",
  "Every transition map is $C^\\infty$ on its domain in $\\R^n$"
 ],
 theorems: [
  "$T_pM$ is an $n$-dimensional vector space, independent of the chart.",
  "A smooth map has a linear differential.",
  "Inverse function theorem: a map with invertible differential is a local diffeomorphism.",
  "Regular values have submanifold preimages.",
  "Partitions of unity exist (from second countability), so every manifold admits a Riemannian metric and local constructions patch together.",
  "Whitney: every $n$-manifold embeds in $\\R^{2n}$.",
  "Sard: critical values have measure zero.",
  "Stokes: $\\int_M d\\omega=\\int_{\\partial M}\\omega$.",
  "Classification: the connected 1-manifolds without boundary are $\\R$ and $S^1$ (with boundary, also $[0,1]$ and $[0,1)$).",
  "Connected closed surfaces (compact, without boundary) are classified by genus and orientability: the sphere, the connected sums of tori, and the connected sums of projective planes."
 ],
 comments: [
  "Two parents: [[top]] for the space and [[rn]] for the model space the charts land in.",
  "Adding a compatible group structure gives [[lg]]; adding tensor fields gives manifolds with tensor fields, and a Lorentzian metric with Einstein's equations gives general relativity."
 ],
 modelcomments: [
  "The dimension $n$ is well defined (Brouwer). Classification of connected closed manifolds: dimension 1 (the circle; the line in the non-compact case), dimension 2 (genus and orientability), dimension 3 (geometrization, Perelman 2003, decomposes every closed 3-manifold into geometric pieces, so homeomorphism of closed 3-manifolds is decidable); in dimension $\\ge4$ the homeomorphism problem for closed manifolds given by finite triangulations is undecidable (Markov 1958), so no algorithmic classification exists there, though partial classifications (simply connected 4-manifolds up to homeomorphism, Freedman) do. This is the tree's only undecidability result of a geometric kind.",
  "Smooth structures need not be unique: $\\R^4$ has uncountably many exotic ones (Donaldson, Freedman), $S^7$ has 28 (Milnor 1956). A Riemannian metric always exists; a Lorentzian one is a further condition."
 ],
 lean: {
  code: "class ChartedSpace (H : Type*) [TopologicalSpace H] (M : Type*) [TopologicalSpace M] where\n  atlas : Set (PartialHomeomorph M H)\n  chartAt : M → PartialHomeomorph M H\n  mem_chart_source : ∀ x, x ∈ (chartAt x).source\n  chart_mem_atlas : ∀ x, chartAt x ∈ atlas\nclass IsManifold (I : ModelWithCorners 𝕜 E H) (n : WithTop ℕ∞) (M : Type*) [TopologicalSpace M] [ChartedSpace H M] : Prop where\n  compatible : ∀ {e e' : PartialHomeomorph M H}, e ∈ atlas H M → e' ∈ atlas H M → e.symm ≫ₕ e' ∈ contDiffGroupoid n I\n-- a smooth real n-manifold:  [ChartedSpace (EuclideanSpace ℝ (Fin n)) M] [IsManifold (𝓡 n) ∞ M]",
  notes: [
   "This entry's three axioms are split between two classes: `ChartedSpace H M` gives the atlas (charts as partial homeomorphisms to a model space `H`, covering `M`), and the mixin `IsManifold I n M` says that the transition maps lie in the groupoid of `C^n` maps, with `n = ∞` for smooth and `n = ω` for analytic manifolds. The model `ModelWithCorners` allows boundaries and corners (`𝓡 n` for `ℝⁿ`, `𝓡∂ n` for the half-space); Hausdorff and second countability are the usual separate mixins `T2Space`, `SecondCountableTopology`. Tangent spaces `TangentSpace I x`, the tangent bundle `TangentBundle I M`, smooth maps `ContMDiff`, the differential `mfderiv`, vector fields, and Lie groups (`LieGroup`) follow; differential forms, orientation, Stokes and the classification of surfaces are not yet in Mathlib.",
   "Key theorems present: `mfderiv` is linear, the chain rule `mfderiv_comp`, the inverse function theorem on normed spaces `HasStrictFDerivAt.toOpenPartialHomeomorph`, partitions of unity `SmoothPartitionOfUnity` (`exists_contMDiffMap_zero_one_of_isClosed`), and the existence of smooth bump functions; Whitney embedding for compact manifolds `exists_embedding_euclidean_of_compact`; Sard's theorem is not in Mathlib."
  ],
  diff: "Mathlib's manifolds are more general (any model space, corners, any smoothness class, over `ℝ` or `ℂ`), and the entry's three axioms are two classes plus two mixins. The tangent space is defined as a copy of the model space at each point (`TangentSpace I x := E`), a definitional trick that avoids equivalence classes of curves or derivations; the atlas defines it intrinsically. The topological invariance of dimension remains unformalized."
 }
},
lg: {
 featured: ["f:lg:su2", "f:lg:lor", "f:lg:so3"],
 name: "Lie Groups",
 summary: "A Lie group is a group that is also a real manifold, with multiplication and inversion smooth.",
 symbols: "None: the group symbols $\\circ$, $e$ on the manifold.",
 definitions: "Lie algebra $\\mathfrak g:=T_eG$ with the bracket of left-invariant vector fields ([[la]]); exponential map $\\exp:\\mathfrak g\\to G$; one-parameter subgroups; adjoint representation; connected component; universal cover; compact, semisimple, simple; matrix groups $GL(n)$, $SL(n)$, $O(n)$, $SO(n)$, $U(n)$, $SU(n)$, $Sp(n)$; homogeneous space $G/H$.",
 axioms: [
  "The maps $(a,b)\\mapsto ab$ and $a\\mapsto a^{-1}$ are smooth."
 ],
 theorems: [
  "The Lie algebra determines the group near $e$: $\\exp$ is a diffeomorphism from a neighborhood of $0$ onto a neighborhood of $e$, and a connected group is generated by any such neighborhood.",
  "Cartan's closed subgroup theorem: a closed subgroup is a Lie subgroup; hence the matrix groups are Lie groups.",
  "Homomorphisms of simply connected Lie groups correspond exactly to homomorphisms of their Lie algebras.",
  "Every Lie algebra comes from a unique simply connected Lie group (Lie's third theorem).",
  "A compact Lie group has a bi-invariant Haar measure and a bi-invariant Riemannian metric; its irreducible unitary representations are finite-dimensional and every unitary representation is a direct sum of them (Peter–Weyl).",
  "Every locally Euclidean group is a Lie group (Gleason, Montgomery–Zippin 1952: Hilbert's fifth problem)."
 ],
 comments: [
  "Two parents, [[gr]] and [[rm]]. Smoothness could be weakened to continuity: a topological group that is a manifold is a Lie group (Hilbert's fifth problem; Gleason, Montgomery, Zippin 1952).",
  "Closed subgroups of Lie groups are Lie groups (Cartan), so every matrix group defined by polynomial equations is one."
 ],
 modelcomments: [
  "Lie's correspondence: connected Lie groups are classified up to covering by their Lie algebras; simply connected ones exactly. The simple compact ones are, up to local isomorphism (finite centers and coverings), those with Lie algebra $\\mathfrak{su}(n)$ for $n\\ge2$, $\\mathfrak{so}(n)$ for $n=3$ or $n\\ge5$, $\\mathfrak{sp}(n)$ for $n\\ge1$, with the low-dimensional coincidences $\\mathfrak{so}(3)\\cong\\mathfrak{su}(2)\\cong\\mathfrak{sp}(1)$, $\\mathfrak{so}(5)\\cong\\mathfrak{sp}(2)$, $\\mathfrak{so}(6)\\cong\\mathfrak{su}(4)$, and five exceptional ones, mirroring the classification in [[la]]; $SO(4)$ is not simple, $SO(2)$ is abelian, and $SU(n)$ itself is simple only modulo its center $\\Z/n$.",
  "Symmetries of physics are Lie groups: the Lorentz group $O(3,1)$ and Poincaré for spacetime, $U(1)\\times SU(2)\\times SU(3)$ for the Standard Model, $SU(2)$ for spin. Noether's theorem turns each one-parameter subgroup of symmetries of the action (of the Lagrangian) into a conserved quantity; a one-parameter group that is not a symmetry of the action yields nothing."
 ],
 lean: {
  code: "class LieGroup {𝕜 : Type*} [NontriviallyNormedField 𝕜] {H : Type*} [TopologicalSpace H] {E : Type*} [NormedAddCommGroup E] [NormedSpace 𝕜 E]\n    (I : ModelWithCorners 𝕜 E H) (n : WithTop ℕ∞) (G : Type*) [Group G] [TopologicalSpace G] [ChartedSpace H G] : Prop\n    extends ContMDiffMul I n G where\n  contMDiff_inv : ContMDiff I I n fun a : G => a⁻¹\n-- ContMDiffMul I n G : the multiplication (a, b) ↦ a * b is C^n\n-- the Lie algebra:  LeftInvariantDerivation I G, with its LieAlgebra 𝕜 instance",
  notes: [
   "A Lie group is a `Prop`-mixin on a type that is already a group (`Group G`) and a charted space, exactly the two parents of this entry: `ContMDiffMul` says multiplication is smooth and the class adds smoothness of inversion, the entry's one axiom. The Lie algebra is realized as left-invariant derivations (`LeftInvariantDerivation I G`, with a `LieAlgebra 𝕜` instance), matching this entry's definition; the exponential map, one-parameter subgroups, the adjoint representation and Cartan's closed-subgroup theorem are not yet in Mathlib, while the matrix groups `Matrix.GeneralLinearGroup`, `Matrix.SpecialLinearGroup`, `Matrix.orthogonalGroup`, `Matrix.unitaryGroup` exist as groups and as topological groups.",
   "Between the two parents Mathlib has `IsTopologicalGroup G` (continuous multiplication and inversion), the optional box of the comparison, and `LieAddGroup` for the additive case; `Circle` and `Real` are instances of `LieGroup`."
  ],
  diff: "Identical definition, as a mixin. Almost all of this entry's key theorems (the exponential map, the correspondence between Lie algebra homomorphisms and group homomorphisms, Lie's third theorem, Haar measure on compact groups (present separately as `MeasureTheory.Measure.haar`), the classification, Hilbert's fifth problem) are absent: Lie theory is one of the thinner parts of Mathlib, and the structure exists chiefly so that `Circle`, `ℝⁿ` and the matrix groups can be spoken of uniformly."
 }
}
};
