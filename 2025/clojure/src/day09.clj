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
(def input (parse (slurp "../input/day09.txt")))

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
(println "Part 1: " (part1 input))

;; Part 2:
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

(defn cross? [[x y] [hv [a b] c]]
  (case hv
    :v (and (<= x c) (<= a y) (< y b))
    :h (and (<= y c) (<= a x) (< x b))
    ))

(defn cross-edges? [[hv [a b] c] [hv' [a' b'] c']]
  (if (= hv hv')
    false
    (and (< a c' b) (< a' c b'))))

(defn in-poly? [edges point]
  (let [{hs :h vs :v} edges
        hor?          (odd? (count (filter (partial cross? point) hs)))
        ver?          (odd? (count (filter (partial cross? point) vs)))]
    (or hor? ver?)))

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

(defn part2 [points]
  (let [pairs (get-pairs points)
        edges (make-edges points)]
    (->>
      pairs
      (filter (partial rec-in-poly? edges))
      (map (partial apply area))
      (apply max)
      )))

(part2 sample)
(println "Part 2: " (part2 input))
