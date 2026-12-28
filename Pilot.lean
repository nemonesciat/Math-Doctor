theorem checked0 : ∀ i : Fin 11, let x : Int := (i.val : Int) + (6); ((((2 : Int) * x) + (7 : Int)) > (17 : Int)) := by decide
#print axioms checked0

theorem checked1 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (5); (¬ ((((2 : Int) * x) + (7 : Int)) > (17 : Int))) := by decide
#print axioms checked1

theorem checked2 : ∀ i : Fin 7, let x : Int := (i.val : Int) + (10); ((((3 : Int) * x) + (2 : Int)) > (29 : Int)) := by decide
#print axioms checked2

theorem checked3 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (9); (¬ ((((3 : Int) * x) + (2 : Int)) > (29 : Int))) := by decide
#print axioms checked3

theorem checked4 : ∀ i : Fin 5, let x : Int := (i.val : Int) + (12); ((((4 : Int) * x) + (3 : Int)) > (47 : Int)) := by decide
#print axioms checked4

theorem checked5 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (11); (¬ ((((4 : Int) * x) + (3 : Int)) > (47 : Int))) := by decide
#print axioms checked5

theorem checked6 : ∀ i : Fin 12, let x : Int := (i.val : Int) + (5); ((((5 : Int) * x) + (1 : Int)) > (21 : Int)) := by decide
#print axioms checked6

theorem checked7 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (4); (¬ ((((5 : Int) * x) + (1 : Int)) > (21 : Int))) := by decide
#print axioms checked7

theorem checked8 : ∀ i : Fin 6, let x : Int := (i.val : Int) + (11); ((((6 : Int) * x) + (6 : Int)) > (66 : Int)) := by decide
#print axioms checked8

theorem checked9 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (10); (¬ ((((6 : Int) * x) + (6 : Int)) > (66 : Int))) := by decide
#print axioms checked9

theorem checked10 : ∀ i : Fin 13, let x : Int := (i.val : Int) + (4); ((((7 : Int) * x) + (6 : Int)) > (27 : Int)) := by decide
#print axioms checked10

theorem checked11 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (3); (¬ ((((7 : Int) * x) + (6 : Int)) > (27 : Int))) := by decide
#print axioms checked11

theorem checked12 : ∀ i : Fin 9, let x : Int := (i.val : Int) + (8); ((((8 : Int) * x) + (4 : Int)) > (60 : Int)) := by decide
#print axioms checked12

theorem checked13 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (7); (¬ ((((8 : Int) * x) + (4 : Int)) > (60 : Int))) := by decide
#print axioms checked13

theorem checked14 : ∀ i : Fin 7, let x : Int := (i.val : Int) + (10); ((((9 : Int) * x) + (6 : Int)) > (87 : Int)) := by decide
#print axioms checked14

theorem checked15 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (9); (¬ ((((9 : Int) * x) + (6 : Int)) > (87 : Int))) := by decide
#print axioms checked15

theorem checked16 : ∀ i : Fin 10, let x : Int := (i.val : Int) + (7); (((x * x) + (4 : Int)) ≥ (48 : Int)) := by decide
#print axioms checked16

theorem checked17 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (6); (¬ (((x * x) + (4 : Int)) ≥ (48 : Int))) := by decide
#print axioms checked17

theorem checked18 : ∀ i : Fin 9, let x : Int := (i.val : Int) + (8); (((x * x) + (2 : Int)) ≥ (61 : Int)) := by decide
#print axioms checked18

theorem checked19 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (7); (¬ (((x * x) + (2 : Int)) ≥ (61 : Int))) := by decide
#print axioms checked19

theorem checked20 : ∀ i : Fin 14, let x : Int := (i.val : Int) + (3); (((x * x) + (5 : Int)) ≥ (13 : Int)) := by decide
#print axioms checked20

theorem checked21 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (2); (¬ (((x * x) + (5 : Int)) ≥ (13 : Int))) := by decide
#print axioms checked21

theorem checked22 : ∀ i : Fin 14, let x : Int := (i.val : Int) + (3); (((x * x) + (4 : Int)) ≥ (13 : Int)) := by decide
#print axioms checked22

theorem checked23 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (2); (¬ (((x * x) + (4 : Int)) ≥ (13 : Int))) := by decide
#print axioms checked23

theorem checked24 : ∀ i : Fin 7, let x : Int := (i.val : Int) + (10); (((x * x) + (5 : Int)) ≥ (104 : Int)) := by decide
#print axioms checked24

theorem checked25 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (9); (¬ (((x * x) + (5 : Int)) ≥ (104 : Int))) := by decide
#print axioms checked25

theorem checked26 : ∀ i : Fin 14, let x : Int := (i.val : Int) + (3); (((x * x) + (7 : Int)) ≥ (16 : Int)) := by decide
#print axioms checked26

theorem checked27 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (2); (¬ (((x * x) + (7 : Int)) ≥ (16 : Int))) := by decide
#print axioms checked27

theorem checked28 : ∀ i : Fin 10, let x : Int := (i.val : Int) + (7); (((x * x) + (4 : Int)) ≥ (48 : Int)) := by decide
#print axioms checked28

theorem checked29 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (6); (¬ (((x * x) + (4 : Int)) ≥ (48 : Int))) := by decide
#print axioms checked29

theorem checked30 : ∀ i : Fin 5, let x : Int := (i.val : Int) + (12); (((x * x) + (6 : Int)) ≥ (149 : Int)) := by decide
#print axioms checked30

theorem checked31 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (11); (¬ (((x * x) + (6 : Int)) ≥ (149 : Int))) := by decide
#print axioms checked31

theorem checked32 : ∀ i : Fin 7, let x : Int := (i.val : Int) + (10); (((x % (2 : Int)) ≠ (1 : Int)) ∨ (x ≥ (10 : Int))) := by decide
#print axioms checked32

theorem checked33 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (9); (¬ (((x % (2 : Int)) ≠ (1 : Int)) ∨ (x ≥ (10 : Int)))) := by decide
#print axioms checked33

theorem checked34 : ∀ i : Fin 7, let x : Int := (i.val : Int) + (10); (((x % (3 : Int)) ≠ (0 : Int)) ∨ (x ≥ (10 : Int))) := by decide
#print axioms checked34

theorem checked35 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (9); (¬ (((x % (3 : Int)) ≠ (0 : Int)) ∨ (x ≥ (10 : Int)))) := by decide
#print axioms checked35

theorem checked36 : ∀ i : Fin 10, let x : Int := (i.val : Int) + (7); (((x % (4 : Int)) ≠ (2 : Int)) ∨ (x ≥ (9 : Int))) := by decide
#print axioms checked36

theorem checked37 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (6); (¬ (((x % (4 : Int)) ≠ (2 : Int)) ∨ (x ≥ (9 : Int)))) := by decide
#print axioms checked37

theorem checked38 : ∀ i : Fin 15, let x : Int := (i.val : Int) + (2); (((x % (5 : Int)) ≠ (1 : Int)) ∨ (x ≥ (3 : Int))) := by decide
#print axioms checked38

theorem checked39 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (1); (¬ (((x % (5 : Int)) ≠ (1 : Int)) ∨ (x ≥ (3 : Int)))) := by decide
#print axioms checked39

theorem checked40 : ∀ i : Fin 11, let x : Int := (i.val : Int) + (6); (((x % (6 : Int)) ≠ (5 : Int)) ∨ (x ≥ (9 : Int))) := by decide
#print axioms checked40

theorem checked41 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (5); (¬ (((x % (6 : Int)) ≠ (5 : Int)) ∨ (x ≥ (9 : Int)))) := by decide
#print axioms checked41

theorem checked42 : ∀ i : Fin 12, let x : Int := (i.val : Int) + (5); (((x % (7 : Int)) ≠ (4 : Int)) ∨ (x ≥ (8 : Int))) := by decide
#print axioms checked42

theorem checked43 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (4); (¬ (((x % (7 : Int)) ≠ (4 : Int)) ∨ (x ≥ (8 : Int)))) := by decide
#print axioms checked43

theorem checked44 : ∀ i : Fin 11, let x : Int := (i.val : Int) + (6); (((x % (8 : Int)) ≠ (5 : Int)) ∨ (x ≥ (12 : Int))) := by decide
#print axioms checked44

theorem checked45 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (5); (¬ (((x % (8 : Int)) ≠ (5 : Int)) ∨ (x ≥ (12 : Int)))) := by decide
#print axioms checked45

theorem checked46 : ∀ i : Fin 10, let x : Int := (i.val : Int) + (7); (((x % (9 : Int)) ≠ (6 : Int)) ∨ (x ≥ (8 : Int))) := by decide
#print axioms checked46

theorem checked47 : ∀ i : Fin 1, let x : Int := (i.val : Int) + (6); (¬ (((x % (9 : Int)) ≠ (6 : Int)) ∨ (x ≥ (8 : Int)))) := by decide
#print axioms checked47
