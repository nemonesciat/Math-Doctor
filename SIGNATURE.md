# Can Qwen select an intervention without an answer key?

**The model benefited from seeing different versions of a question. The direction selector did not improve on that simple control.** On 16 fresh questions, the original prompt yielded nine correct operation choices. Plurality voting over four views yielded eleven, retaining all nine original successes. The selector always tied or lost to the unmodified arm on agreement, so its specified tie-break chose the unmodified arm on every item.

## Equal-budget comparison

Each arm used 6,080 prompt tokens and 68 generated tokens, including four repeat checks. All 16 repeats agreed. This is 272 generated decisions plus 16 unlabelled calibration embeddings. Each offline selector was charged the full shared record. In deployment, plain voting would require only four calls per item, and one direct answer would require just one. The experiment therefore tests whether intervention adds value beyond a matched presentation control. The 9 to 11 comparison by itself is not an equal-call improvement.

| Layer 39 condition | Original | Paraphrase | Menu rotation | Changed matrix | Four-view vote |
|---|---:|---:|---:|---:|---:|
| Frozen model | 9 | 7 | 11 | 12 | 11 |
| Recheck minus copy | 9 | 8 | 11 | 12 | 11 |
| Opposite sign | 9 | 8 | 11 | 12 | 11 |
| Random unit vector | 9 | 8 | 11 | 12 | 11 |

The interventions changed only 1, 2 and 1 of 64 decoded decisions respectively, all on paraphrases. Even an evaluator allowed to choose the best arm after seeing the answers could solve only the same nine base items. A random arm per question, pooled plurality and consistency-based selection each scored eleven. None of this identifies a minimum steering dimension. The searched span contains two directions, but only the listed signed probes were tested.

Under the unmodified model, the decoded operation agreed with the original on 9/16 paraphrases, 5/16 menu rotations and 13/16 transformed matrices. The most disruptive change altered the operation associated with the draft letter as well as the menu. All four views agreed on just three items, all correct. This sample is too small to treat unanimity as a certificate. These paired views are one benchmark of 16 questions, not 64 independent problems.

## Do nearby vectors encode the same operation?

A separate pass measured 100 final-token representations (2,048 coordinates each). For each item we looked for the most similar *other* base item by cosine, excluding every version of the same item ID. Bare questions were compared to bare base questions and full prompts to full base prompts. We also compared to four task descriptions from the operation menu. Entries count matching operation labels out of 16. The nearest-neighbor column measures grouping using labels for evaluation. It is not an answer-key-free classifier.

| Query | Same operation as nearest other item | Nearest description correct | Word overlap, nearest other item | Word overlap, description |
|---|---:|---:|---:|---:|
| Full original | 14 | 4 | 11 | 4 |
| Full paraphrase | 8 | 4 | 0 | 4 |
| Full rotated menu | 16 | 4 | 11 | 4 |
| Full transformed input | 12 | 4 | 11 | 4 |
| Bare original | 16 | 12 | 16 | 16 |
| Bare paraphrase | 12 | 8 | 8 | 8 |

Removing the menu and draft and changing the suffix changed which references were closest. All 16 full original prompts were closest to the determinant description. The four bare descriptions alone are poor anchors for the full chat format. Conversely, the perfect nearest-neighbor grouping of bare original questions is also achieved by a post-hoc word-overlap control (Jaccard similarity of lowercase ASCII word sets, ties by first index). Templates matter. In rotated prompts 14 of 16 nearest neighbors even shared the target letter position, because a menu rotation can match another item's layout. These measurements do not isolate a semantic subspace. The fixed matrix families also differ in shape.

## Exploratory layer 20 results

Each arm used the same 1,399 input tokens and 16 single-token outputs on the original views. We reused the untreated responses. After inspecting the layer 39 results we moved the interventions to layer 20, then added one direction built from past behavior. We took the first eight eligible Pilot H items with both a revised and a repeated draft, embedded the two draft prompts per item, averaged the unit-vector differences (revised minus repeated), and normalized the result. This used 16 additional embedding calls and no correctness labels. Draft letters can confound the contrast.

| Direction | Correct out of 16 | Changed | Repaired | Spoiled |
|---|---:|---:|---:|---:|
| Untreated | 9 | 0 | 0 | 0 |
| Recheck minus copy | 8 | 6 | 2 | 3 |
| Opposite sign | 9 | 5 | 2 | 2 |
| Random unit vector | 12 | 7 | 4 | 1 |
| Revised minus repeated | 10 | 8 | 3 | 2 |

A single direction can change several decisions. Whether those changes help is harder to predict. An evaluator allowed to pick a correct response per item could reach 12 with baseline and the behavior direction, 13 with baseline and both signs of the instruction contrast, or 13 with baseline and random alone. All arms combined cover 14. These are hindsight ceilings on the sampled outputs. They give neither a minimum intervention dimension nor a guarantee of preserving known answers. One random draw gives no estimate of typical random performance. Testing independent seeds and holding out entire operation families would help distinguish a useful direction from incidental movement.

Across both stages we generated 336 decisions and made 132 embedding calls including the 100 representation measurements. Calibration overhead differs across methods. No model learned to choose a layer or direction.

[Behavior direction](self_axis.py) · [Layer comparison](middle.jsonl) · [Behavior decisions](self.jsonl) · [Scoring](score_middle.py)

## Two meanings of signature

A representation signature describes a question relative to other questions. A response signature describes an operation by how its output changes when we transform its input. The former can help recognize a task. The latter can sometimes identify a function exactly under a stated promise.

### Geometry of representations

For nonzero hidden vector h and nonzero anchors aᵢ, record the cosines

    sᵢ(h) = ⟨h,aᵢ⟩ / (‖h‖ ‖aᵢ‖).

A common orthogonal transformation of the hidden vector and all anchors preserves these numbers. Each vector can also be rescaled independently by a positive factor. If the anchors span the space these cosines determine the unit direction because two matching unit vectors differ by a vector orthogonal to every anchor. With a smaller span some distinctions can disappear. Four anchors do not generally identify a direction in 2,048 dimensions.

This is a property of the measurement. A paraphrase need not act by such a rotation. Changing the prompt may change the representation nonlinearly. Rotating a single activation while leaving the model readout fixed may change the answer. Nor are magnitude and direction always sufficient statistics for the network computation.

### Geometry of operations

Suppose a black box implements one of four operations on nonsingular integral 2 by 2 matrices. Let y be its output on M, and z its output on 2MJ, where J exchanges the columns. The fourth operation adds the largest Smith factor of M to the rational right nullity of M with one extra zero column.

| Promised operation | Response law | Why |
|---|---|---|
| Signed determinant | z = −4y, y ≠ 0 | Two column scalings and a swap |
| Largest positive Smith factor | z = 2y, y ≥ 1 | Swap is unimodular and scaling doubles both factors |
| Right nullity | y = z = 0 | Full column rank |
| Combined quantity | z = 2y − 1, y ≥ 2 | Appending a zero column adds one to nullity |

For example, determinant and largest Smith factor both return 6 on diag(1,6). The transformed answers are −24 and 12. No predetermined numerical answer is needed to tell those two functions apart. One query on a well-chosen matrix could already separate this particular menu. The pair works even when the original matrix is given to us.

[Signature.lean](Signature.lean) verifies that the decoder accepts exactly the stated laws and that they do not overlap. It assumes the laws. The matrix derivations above are separate. [response_law.py](response_law.py) implements the test for trusted callables.

```python
from response_law import probe
def unknown(m):
    (a,b),(c,d) = m
    return a*d - b*c
assert probe(unknown, [[1,0],[0,6]]) == "det"
```

A match does not establish that an arbitrary black box obeys a law everywhere. In particular, one can consistently compute the wrong operation. An independent description of what the question asks remains necessary. A general real rotation can even destroy integrality. Rational rank survives an invertible rational change of coordinates, whereas Smith factors are preserved by unimodular integer changes.

## Frozen-model design

[Protocol](SIGNATURE-PROTOCOL.md) · [Sampler](signature_trial.py) · [Scorer](score_signature.py) · [Decisions](signatures.jsonl) · [Cosines](cosines.json)

We used the same local Qwen4-35B-A3B-Uncensored-AD-IQ2_XS with its existing Uncensored-Repair-LoRA and llama.cpp b13710. No fitting, training, weight edits or test-label selection. A researcher specified a contrast between rechecking and copying. Sixteen extra embedding calls on eight earlier Pilot H questions give the mean difference between unit last-token representations under those two instructions. Normalize that difference. Test it at layer range 39..39 with either sign, alongside one random unit direction (NumPy seed 917) and a no-intervention control. This transfers a final-token direction to another layer and all input positions. The representation spaces need not align. The controller chooses among supplied interventions. Qwen does not autonomously invent the contrast or run an optimizer.

Sixteen new matrix questions each have four views. We paraphrase the request, rotate the menu by one slot, or double the matrix and reverse its columns, each relative to the original. The draft letter stays fixed, so rotating the menu also changes the draft's semantic meaning. Responses are decoded to operations before comparing them. Scale and permutation preserve which operation is requested even when they change its value. The menu is predefined. Only one letter is generated per prompt. This measures task recognition, not open-ended proof skill.

The selector counts agreement across views per intervention, preferring the unmodified model on ties. It returns the winning arm's most frequent operation. No answer labels enter this choice. The evaluator uses the requested operation to score it. The oracle instead uses the answers to count opportunities and is unattainable without further information.

## Related work

- [Burns et al.](https://arxiv.org/abs/2212.03827) study unsupervised elicitation of latent knowledge. [Farquhar et al.](https://arxiv.org/abs/2312.10029) show how consistency objectives can pick up salient features other than truth. We do not train a probe.

- [Moschella et al.](https://arxiv.org/abs/2209.15430) develop relative representations using anchors. [Davidson et al.](https://arxiv.org/abs/2505.12075) investigate representations of tasks elicited through different prompting methods.
- [Turner et al.](https://arxiv.org/abs/2308.10248) study activation engineering, and [Tan et al.](https://arxiv.org/abs/2407.12404) examine reliability across inputs. [Yu et al.](https://arxiv.org/abs/2607.18100) investigate escaping recurrent reasoning loops. Our responses are operation choices, with no extended reasoning traces.
- [Pezeshkpour and Hruschka](https://arxiv.org/abs/2308.11483) study option-order sensitivity. A rotated menu here is a discrete relabeling, separate from rotating a vector space.

## Replay

Run `python score_middle.py` for the exploratory table. To regenerate these decisions follow the server instructions below with layer range 20 20 and `--signature-middle` followed by the arm name. For the self arm generate its array with `--self-axis` on the unmodified embedding server.

Run python score_signature.py and python signature_geometry.py from the checkout. The latter uses the stored Gram matrix. Run lean Signature.lean and python basin_checks.py --signature to check the decoder and regenerate the concrete arithmetic certificates for both [base](SignatureBase.lean) and [changed](SignatureChanged.lean) matrices. No embedding arrays, model or fitted parameters are needed to replay the scores.

To generate new measurements use reproduce.py with --port and a new --output on a compatible isolated local server. Use --signature-axis with an embedding server (unpooled, no normalization) to save the NumPy direction. Pass that array, an arm name and a temporary file path to signature_trial.write_vector(path, arm, u). For each non-plain generation server supply --control-vector FILE --control-vector-layer-range 39 39. The --signature option labels the arm and does not configure the server. Use --signature-geometry separately on the unmodified embedding server. The archived cosines are rounded to nine decimal places.
