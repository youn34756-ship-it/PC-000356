import Std

namespace PC356

set_option maxRecDepth 40000
set_option maxHeartbeats 0

def length : Nat := 12
def sites : List Nat := List.range length
def mask : Nat := 2 ^ length - 1

def rotate (s r : Nat) : Nat := ((s <<< r) ||| (s >>> (length - r))) &&& mask

def reflect (s : Nat) : Nat :=
  sites.foldl (fun acc j =>
    if s.testBit j then acc ||| (1 <<< ((length - j) % length)) else acc) 0

def popcount (s : Nat) : Nat :=
  sites.foldl (fun n j => if s.testBit j then n + 1 else n) 0

def parity (s : Nat) : Int := if popcount s % 2 = 0 then 1 else -1

def kick (s : Nat) : Int :=
  if (3 + popcount (s ^^^ rotate s 1) / 2) % 2 = 0 then 1 else -1

def signedTraces (r : Nat) (reflected : Bool) : Int × Int :=
  (List.range (2 ^ length)).foldl (fun (q, dq) s =>
    if rotate (if reflected then reflect s else s) r = s then
      (q + parity s, dq + parity s * kick s)
    else (q, dq)) (0, 0)

def rotations : List (Int × Int) :=
  [(0, -128), (2, -2), (4, -4), (8, -8), (0, -8), (2, -2),
   (64, -64), (2, -2), (0, -8), (8, -8), (4, -4), (2, -2)]

def reflections : List (Int × Int) :=
  [(0, -128), (64, 0), (0, -128), (64, 0), (0, -128), (64, 0),
   (0, -128), (64, 0), (0, -128), (64, 0), (0, -128), (64, 0)]

def orders : List Nat := [1, 2, 3, 4, 6, 12]

def mobius : Nat → Int
  | 1 => 1
  | 2 | 3 => -1
  | 6 => 1
  | _ => 0

def ramanujan (order r : Nat) : Int :=
  orders.foldl (fun a j =>
    if Nat.gcd order r % j = 0 then a + (j : Int) * mobius (order / j) else a) 0

def sectorIndices (rot ref : List (Int × Int)) (order : Nat) (sign : Int) : Int × Int :=
  let (q, dq) := sites.foldl (fun (q, dq) r =>
    let c := ramanujan order r
    let (qr, dqr) := rot[r]!
    let (qf, dqf) := ref[r]!
    (q + c * (qr + sign * qf), dq + c * (dqr + sign * dqf))) (0, 0)
  ((q + dq) / 48, (q - dq) / 48)

def bounds (rot ref : List (Int × Int)) : Nat × Nat :=
  (orders.flatMap fun order => [sectorIndices rot ref order 1, sectorIndices rot ref order (-1)])
    |>.foldl (fun (n, m) (a, b) => (n + a.natAbs, m + b.natAbs)) (0, 0)

theorem rotationTraces : (sites.map fun r => signedTraces r false) = rotations := by decide

theorem reflectionTraces : (sites.map fun r => signedTraces r true) = reflections := by decide

theorem indexBounds :
    bounds (sites.map fun r => signedTraces r false) (sites.map fun r => signedTraces r true) =
      (116, 104) := by
  rw [rotationTraces, reflectionTraces]
  decide

end PC356

#print axioms PC356.indexBounds
