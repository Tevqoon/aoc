(ns day01
  (:require [clojure.string :as str]))

(defn parseline [line]
  (let [first-char (first line)
        num        (parse-long (subs line 1))]
    (case first-char
      \R num
      \L (* num -1))))

(def sample "L68
L30
R48
L5
R60
L55
L1
L99
R14
L82")

(defn parse-lines [s]
  (->> s
    str/split-lines
    (map parseline)))

(def inputlines
  (parse-lines (slurp "../input/day01.txt")))

(def samplelines
  (parse-lines sample))

;; Basic version with generic lispisms
;; (defn part1 [steps]
;;   (defn aux [steps dial nulls]
;;     (if (empty? steps)
;;       nulls
;;       (let [step (first steps)
;;             new-dial (mod (+ dial step 100) 100)]
;;         (if (zero? new-dial)
;;           (aux (rest steps) new-dial (+ 1 nulls))
;;           (aux (rest steps) new-dial nulls)))))
;;   (aux steps 50 0))

;; Using recur
(defn part1 [steps]
  (loop [remaining steps
         dial      50
         nulls     0]
    (if-let [[step & remaining] remaining]
      (let [new-dial (mod (+ dial step 100) 100)]
        (recur remaining
          new-dial
          (if (zero? new-dial) (inc nulls) nulls)))
      nulls)))

(part1 inputlines)

(defn part2 [steps]
  (loop [remaining steps
         dial      50
         nulls     0]
    (if-let [[step & remaining] remaining]
      (let [change   (+ dial step)
            during   (cond
            ;;; A positive change exactly maps to how many times we went around
                       (pos? change)  (quot change 100)
            ;;; A negative change passes 0 an additional time unless we started at 0
                       (neg? change)  (+ (quot (- change) 100)
                                        (if (zero? dial) 0 1))
            ;;; We only end up on 0 if we descend exactly. 
                       (zero? change) 1)
            new-dial (mod (+ change 100) 100)
            ]
        ;; (println [new-dial during])
        (recur remaining new-dial (+ nulls during)))
      nulls)
    ))

(part2 samplelines)
(part2 inputlines)

