#lang racket
;; Macros
(define-syntax-rule (assert expr)
  (when (not expr)
    (error 'assert "Assertion failed: ~s" 'expr)))
;; ----------------------------------------------------
;; Leaf structure
(define (make-leaf symbol weight) (list 'leaf symbol weight))
(define (leaf? object) (eq? (car object) 'leaf))
(define (symbol-leaf object) (cadr object))
(define (weight-leaf object) (caddr object))

;; Node structure
(define (make-code-tree left right)
  (list left 
        right
        (append (symbols left) (symbols right))
        (+ (weight left) (weight right))))
(define (left-branch tree) (car tree))
(define (right-branch tree) (cadr tree))
(define (symbols tree)
  (if (leaf? tree)
      (list (symbol-leaf tree))
      (caddr tree)))
(define (weight tree)
  (if (leaf? tree)
      (weight-leaf tree)
      (cadddr tree)))
;; -----------------------------------------
;; Creating ordered leaf-set
(define (adjoin-set x set)
  (cond ((null? set) (list x))
        ((< (weight x) (weight (car set))) (cons x set))
        (else (cons (car set) 
                    (adjoin-set x (cdr set))))))

(define (make-leaf-set pairs)
  (if (null? pairs) '()
      (let ((pair (car pairs)))
            (adjoin-set (make-leaf (car pair) 
                                   (cadr pair))
                        (make-leaf-set (cdr pairs))))))
;; ---------------------------------------------------
;; Decoding
(define (decode bits tree)
  (define (decode-1 bits current-branch)
    (if (null? bits) 
        '()
        (let ((next-branch (choose-branch (car bits) current-branch)))
          (if (leaf? next-branch)
                  (cons (symbol-leaf next-branch)
                        (decode-1 (cdr bits) tree))
                  (decode-1 (cdr bits) next-branch)))))
  (decode-1 bits tree))

(define (choose-branch bit tree)
  (cond ((= bit 0) (left-branch tree))
        ((= bit 1) (right-branch tree))
        (else (error "bad bit: choose-branch" bit))))
;; Test decoding
(module+ test
  (require rackunit)
  (define sample-tree
    (make-code-tree (make-leaf 'A 4)
                    (make-code-tree
                     (make-leaf 'B 2)
                     (make-code-tree
                      (make-leaf 'D 1)
                      (make-leaf 'C 1)))))
  (define sample-message '(0 1 1 0 0 1 0 1 0 1 1 1 0))
  (check-equal? (decode sample-message sample-tree) '(A D A B B C A)))


;; Encoding
;; Helper procedure `member?` for checking membership
(define (member? element set)
  (cond ((null? set) #f)
        ((equal? element (car set)) #t)
        (else (member? element (cdr set)))))
;; Test `member?`
(module+ test
(require rackunit)
(define set (list 1 2 3 (list 4 5)))
  
(check-true (member? 1 set))
(check-false (member? 0 set))
(check-false (member? 5 set))
(check-true (member? '(4 5) set))
(check-false (member? '(3 5) set))
(check-false (member? '() set))
(check-false (member? '() '())))
;; Encoding procedure
(define (encode message tree)
  (if (null? message)
      '()
      (append (encode-symbol (car message) tree)
              (encode (cdr message) tree))))
(define (encode-symbol symbol tree)
  (cond ((not (member? symbol (symbols tree))) (error "symbol isn't in the tree" symbol))
        ((leaf? tree) '())
        ((member? symbol (symbols (left-branch tree))) (cons 0 (encode-symbol symbol (left-branch tree))))
        ((member? symbol (symbols (right-branch tree))) (cons 1 (encode-symbol symbol (right-branch tree))))))
;; Test encoding
(module+ test
(require rackunit)
  
(check-equal? (encode-symbol 'A sample-tree) '(0))
(check-equal? (encode-symbol 'B sample-tree) '(1 0))
(check-equal? (encode-symbol 'C sample-tree) '(1 1 1))
(check-equal? (encode-symbol 'D sample-tree) '(1 1 0))
(check-equal? (encode '(A B C D A) sample-tree) '(0 1 0 1 1 1 1 1 0 0))
(check-exn exn:fail? (lambda () (encode-symbol 'E sample-tree)))
(check-equal? (encode '(A D A B B C A) sample-tree) sample-message))
;; Generating Huffman trees
(define (generate-huffman-tree pairs)
	(successive-merge (make-leaf-set pairs)))

(define (successive-merge list)
  (if (null? (cdr list))
      (car list)
      (let ((combined-node (make-code-tree (car list) (cadr list))))
        (successive-merge (adjoin-set combined-node (cddr list))))))

;; Test generating Huffman trees
(module+ test
(require rackunit)
(define pairs (list '(A 4) '(B 2) '(C 1) '(D 1)))
(check-equal? (generate-huffman-tree pairs) '((leaf A 4) ((leaf B 2) ((leaf D 1) (leaf C 1) (D C) 2) (B D C) 4) (A B D C) 8)))

;; -----------------------------------------
;; Song encoding
(define song-pairs '((A 2) (GET 2) (SHA 3) (WAH 1) (BOOM 1) (JOB 2) (NA 16) (YIP 9)))
(define song-text '(GET A JOB SHA NA NA NA NA NA NA NA NA GET A JOB SHA NA NA NA NA NA NA NA NA WAH YIP YIP YIP YIP YIP YIP YIP YIP YIP SHA BOOM))
(define song-tree (generate-huffman-tree song-pairs))

;; ------------------------------------------
;; D2
(define four-letter-list '((A 1)(B 1)(C 1)(D 1)))
(define six-letter-list '((A 1)(B 1)(C 1)(D 1)(E 1)(F 1)))
(define four-letter-text '(A B C D))
(define six-letter-text '(A B C D E F))
(define four-letter-tree (generate-huffman-tree four-letter-list))
(define six-letter-tree (generate-huffman-tree six-letter-list))
(define four-letter-code (encode four-letter-text four-letter-tree))
(define six-letter-code (encode six-letter-text six-letter-tree))
four-letter-code
six-letter-code

