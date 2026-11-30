; Hoi quy chinh xac tren so huu ti - kiem chung doc lap bang Z3
; Du lieu: (0,1) (1,2) (2,2) (3,4)
; Nghiem do Python tinh: w = (9/10, 9/10)
;
; Chay: z3 toi_uu.smt2
; Ky vong: unsat
;   nghia la: khong co diem (a, b) nao khac w ma SSE(a, b) <= SSE(w)
;   => w la cuc tieu toan cuc duy nhat
(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(define-fun sse ((p Real) (q Real)) Real
  (+ (* (- p 1) (- p 1))
     (* (- (+ p q) 2) (- (+ p q) 2))
     (* (- (+ p (* 2 q)) 2) (- (+ p (* 2 q)) 2))
     (* (- (+ p (* 3 q)) 4) (- (+ p (* 3 q)) 4))))
(assert (<= (sse a b) (sse (/ 9 10) (/ 9 10))))
(assert (not (and (= a (/ 9 10)) (= b (/ 9 10)))))
(check-sat)
