(ns day09
  (:require [clojure.string :as str]))

(defn parse [input]
  (->>
    input
    str/trim
    str/split-lines
    (map #(str/split % #","))
    (mapv (partial map parse-long))
    ))

(def sample (parse "7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3"))
(def input (parse (slurp "input/day09.txt")))

sample

(defn get-pairs [s]
  (let [v (vec s)]
    (for [i (range (count v))
          j (range (inc i) (count v))]
      [(v i) (v j)])))

(defn area [[x1 y1] [x2 y2]]
  (let [[x1 x2] (sort [x1 x2])
        [y1 y2] (sort [y1 y2])]
    (* (inc (- x2 x1)) (inc (- y2 y1)))
    ))

(defn part1 [points]
  (let [pairs (get-pairs points)]
    (->>
      pairs
      (map (partial apply area))
      (apply max)
      )))

(part1 sample)
(println (part1 input))

;; Part 2 stupid:
;; Assumption: Data is already oriented - neighboring entries are neighboring points

(defn make-edges [points]
  (->>
    (map
      (fn [[x y] [x' y']]
        (cond
          (= x x') [:v (sort [y y']) x]
          (= y y') [:h (sort [x x']) y]
          :else    (println "Something went wrong at points" [x y] [x' y'])
          ))
      points (conj (vec (rest points)) (first points)))
    (group-by first)))

(def sedg (make-edges sample))
sedg

;; I'm stupid. testing rectangle vertices is insufficient - we can have a cut.
;; One ray is enough, after that we need to check the intersections of the edges
;; If any rectangle edge fully intersects an opposite polygon edge, they are OUT
(defn cross? [[x y] [hv [a b] c]]
  (case hv
    :v (and (< x c) (<= a y) (< y b))
    :h (and (< y c) (<= a x) (< x b))
    ))

(defn cross-edges? [[hv [a b] c] [hv' [a' b'] c']]
  (if (= hv hv')
    false
    (and (< a c' b) (< a' c b'))))

(cross-edges? [:v [3 5] 2] [:h [1 3] 4])

(defn in-interval? [[x y] [hv [a b] c]]
  (case hv
    :v (and (= x c) (<= a y b))
    :h (and (= y c) (<= a x b))))

(cross? [8 4] [:v [1 7] 11])
(cross? [11 1] [:v [1 7] 11])
(cross? [11 1] [:h [9 11] 7])

(defn in-poly?-dbg [edges point]
  (let [{hs :h vs :v} edges
        hor?          (filter (partial cross? point) hs)
        ver?          (filter (partial cross? point) hs)
        int?          (filter (partial in-interval? point) (concat hs vs))
        ]
    [int? ver? hor?]))

(defn in-poly? [edges point]
  (let [{hs :h vs :v} edges
        hor?          (odd? (count (filter (partial cross? point) hs)))
        ver?          (odd? (count (filter (partial cross? point) vs)))
        int?          (<= 1 (count (filter (partial in-interval? point) (concat hs vs))))
        ]
    (or int? hor? ver?)))

(in-poly? sedg [7 7])
(in-poly?-dbg sedg [7 7])

(in-poly?-dbg sedg [8 4])
(in-poly?-dbg sedg [5 5])

(let [{hs :h vs :v} sedg]
  (def hedg hs)
  (def vedg vs))

sedg
(filter (partial cross-edges? [:h [1 3] 4]) vedg)

(defn rec-in-poly? [edges [[x y] [x' y']]]
  (let [{hs :h vs :v} edges
        vertices      [[x y] [x y'] [x' y] [x' y']]
        v1            [:v (sort [y y']) x]
        v2            [:v (sort [y y']) x']
        h1            [:h (sort [x x']) y]
        h2            [:h (sort [x x']) y']
        ]
    (and
      (every? (partial in-poly? edges) vertices)
      (empty? (filter (partial cross-edges? v1) hs))
      (empty? (filter (partial cross-edges? v2) hs))
      (empty? (filter (partial cross-edges? h1) vs))
      (empty? (filter (partial cross-edges? h2) vs))
      
      )))

(in-poly?-dbg sedg [2 3])
(in-poly?-dbg sedg [2 5])
(in-poly?-dbg sedg [9 3])
(in-poly?-dbg sedg [9 5])
(rec-in-poly? sedg [[2 3] [9 5]])

(defn part2 [points]
  (let [pairs (get-pairs points)
        edges (make-edges points)]
    (->>
      pairs
      (filter (partial rec-in-poly? edges))
      (map (partial apply area))
      (apply max)
      ;; (map (fn [pair] [pair (apply area pair)]))
      )))

(part2 sample)
(println (part2 input))
