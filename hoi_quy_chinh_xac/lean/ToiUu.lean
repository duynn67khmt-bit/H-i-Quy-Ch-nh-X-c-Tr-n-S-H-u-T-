import Mathlib

/-! Hồi quy chính xác trên số hữu tỉ: kiểm chứng độc lập bằng Lean 4.
Dữ liệu: (0,1) (1,2) (2,2) (3,4). Nghiệm do Python tính: w = (9/10, 9/10).
Yêu cầu: `#print axioms` không được có `sorryAx`. -/

/-- Tổng bình phương sai số của đường y = a + b·x trên 4 điểm. -/
def sse (a b : ℚ) : ℚ :=
  (a - 1)^2 + (a + b - 2)^2 + (a + 2*b - 2)^2 + (a + 3*b - 4)^2

/-- Chứng chỉ: phần chênh lệch SSE đúng bằng một tổng bình phương. -/
theorem sse_chenh (a b : ℚ) :
    sse a b - sse (9/10) (9/10) =
      (a - 9/10)^2 + (a + b - 9/5)^2 + (a + 2*b - 27/10)^2 + (a + 3*b - 18/5)^2 := by
  unfold sse
  ring

/-- w = (9/10, 9/10) là cực tiểu toàn cục trên ℚ. -/
theorem toi_uu (a b : ℚ) : sse (9/10) (9/10) ≤ sse a b := by
  have h := sse_chenh a b
  have h0 : 0 ≤ (a - 9/10)^2 + (a + b - 9/5)^2 + (a + 2*b - 27/10)^2 + (a + 3*b - 18/5)^2 := by
    positivity
  linarith

/-- Giá trị nhỏ nhất đúng bằng 7/10. -/
theorem gia_tri_nho_nhat : sse (9/10) (9/10) = 7/10 := by
  unfold sse
  norm_num

#print axioms toi_uu
#print axioms gia_tri_nho_nhat
