;;; =====================================================================
;;; TextCase.lsp - Change TEXT / MTEXT case (Upper / Lower / Title)
;;; CAD Lisp free AutoLISP utility | AutoCAD 2018+ (Windows)
;;; Version : 1.0.0
;;; Command : TCASE
;;; Usage   : Type TCASE, choose Upper, Lower or Title, then select
;;;           TEXT / MTEXT objects. Only the letter case changes.
;;; Notes   : MTEXT containing formatting codes (braces / backslash
;;;           codes) or very long MTEXT split over several DXF groups
;;;           is skipped and reported, so formatting is never broken.
;;;           The whole operation is one UNDO group. Nothing is saved.
;;; License : Free to use and share. No warranty.
;;; =====================================================================
(vl-load-com)

(defun tcase:title (s / i ch out capitalize)
  (setq i 1 out "" capitalize T)
  (while (<= i (strlen s))
    (setq ch (substr s i 1))
    (cond
      ((vl-string-search ch "abcdefghijklmnopqrstuvwxyz")
       (setq out (strcat out (if capitalize (strcase ch) ch))
             capitalize nil))
      ((vl-string-search ch "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
       (setq out (strcat out (if capitalize ch (strcase ch T)))
             capitalize nil))
      (T
       (setq out (strcat out ch)
             capitalize T)))
    (setq i (1+ i)))
  out)

(defun tcase:convert (s mode)
  (cond
    ((= mode "Lower") (strcase s T))
    ((= mode "Title") (tcase:title s))
    (T (strcase s))))

(defun c:TCASE (/ *error* mode ss i e ed typ txt changed skipped)
  (setq *error*
    '(lambda (msg)
       (vl-catch-all-apply 'vla-EndUndoMark
         (list (vla-get-ActiveDocument (vlax-get-acad-object))))
       (if (and msg (/= msg "Function cancelled"))
         (princ (strcat "\nTCASE error: " msg " | UNDO is available.")))
       (princ)))
  (initget "Upper Lower Title")
  (setq mode (getkword "\nTCASE: convert to [Upper/Lower/Title] <Upper>: "))
  (if (not mode) (setq mode "Upper"))
  (princ "\nTCASE: select TEXT / MTEXT objects.")
  (setq ss (ssget '((0 . "TEXT,MTEXT"))) i 0 changed 0 skipped 0)
  (if (not ss)
    (princ "\nTCASE: nothing selected.")
    (progn
      (vl-catch-all-apply 'vla-StartUndoMark
        (list (vla-get-ActiveDocument (vlax-get-acad-object))))
      (repeat (sslength ss)
        (setq e (ssname ss i) i (1+ i)
              ed (entget e)
              typ (cdr (assoc 0 ed))
              txt (cdr (assoc 1 ed)))
        (if (and (= typ "MTEXT")
                 (or (assoc 3 ed)
                     (vl-string-search "{" txt)
                     (vl-string-search "\\" txt)))
          (setq skipped (1+ skipped))
          (progn
            (entmod (subst (cons 1 (tcase:convert txt mode))
                           (assoc 1 ed) ed))
            (setq changed (1+ changed)))))
      (vl-catch-all-apply 'vla-EndUndoMark
        (list (vla-get-ActiveDocument (vlax-get-acad-object))))
      (princ (strcat "\nTCASE: " (itoa changed) " text object(s) converted to "
                     mode " case, " (itoa skipped)
                     " formatted MTEXT skipped. UNDO reverses this."))))
  (princ))

(princ "\nTextCase loaded. Type TCASE to change text case.")
(princ)
