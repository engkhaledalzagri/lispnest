;;; =====================================================================
;;; BlockCounter.lsp - Count block references by name
;;; LispNest free AutoLISP utility | AutoCAD 2018+ (Windows)
;;; Version : 1.0.0
;;; Command : BCNT
;;; Usage   : Type BCNT, then choose All (whole current space) or
;;;           Selection (pick an area). A sorted count per block name
;;;           is reported on the command line. Dynamic blocks are
;;;           counted by their effective (real) name. Nothing in the
;;;           drawing is changed.
;;; License : Free to use and share. No warranty; check results before
;;;           using them for quantities or construction.
;;; =====================================================================
(vl-load-com)

(defun bcnt:effective-name (ename / obj name)
  (setq obj (vlax-ename->vla-object ename)
        name (vl-catch-all-apply 'vla-get-EffectiveName (list obj)))
  (if (or (vl-catch-all-error-p name) (not name) (= name ""))
    (cdr (assoc 2 (entget ename)))
    name))

(defun c:BCNT (/ choice ss i e name counts pair total sorted)
  (initget "All Selection")
  (setq choice (getkword "\nBCNT: count blocks in [All/Selection] <Selection>: "))
  (setq ss (if (= choice "All")
             (ssget "_X" (list '(0 . "INSERT") (cons 410 (getvar "CTAB"))))
             (ssget '((0 . "INSERT"))))
        i 0 counts nil total 0)
  (if (not ss)
    (princ "\nBCNT: no block references found.")
    (progn
      (repeat (sslength ss)
        (setq e (ssname ss i) i (1+ i)
              name (bcnt:effective-name e)
              total (1+ total))
        (if (setq pair (assoc name counts))
          (setq counts (subst (cons name (1+ (cdr pair))) pair counts))
          (setq counts (cons (cons name 1) counts))))
      (setq sorted
        (vl-sort counts
          '(lambda (a b)
             (if (= (cdr a) (cdr b))
               (< (strcase (car a)) (strcase (car b)))
               (> (cdr a) (cdr b))))))
      (princ (strcat "\nBCNT: " (itoa total) " block reference(s), "
                     (itoa (length sorted)) " distinct block(s):"))
      (foreach pair sorted
        (princ (strcat "\n  " (car pair) " : " (itoa (cdr pair)))))))
  (princ))

(princ "\nBlockCounter loaded. Type BCNT to count blocks.")
(princ)
