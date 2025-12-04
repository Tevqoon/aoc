(ns day04
  (:require [clojure.string :as str]))

(defn parse
  [input]
  (->>
    input
    str/trim
    str/split-lines
    (mapv (partial mapv (partial = \@)))))

(def sample
  (parse "..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."))

(def input (->> "input/day04.txt" slurp parse))

(def neighbors
  (for [x     [-1 0 1]
        y     [-1 0 1]
        :when (not= [x y] [0 0])]
    [x y]))

(defn removable? [grid x y]
  (< (count (filter (fn [[dx dy]] (get-in grid [(+ x dx) (+ y dy)])) neighbors))
    4))

(defn part1 [grid]
  (let [lx (count grid)
        ly (count (first grid))]
    (->>
      (for [x     (range lx)
            y     (range ly)
            :when (get-in grid [x y])]
        (removable? grid x y))
      (filter identity)
      count
      )))

(part1 sample)
(println (part1 input))

(defn step
  "The next state of a cell."
  [grid x y]
  (if (get-in grid [x y])
    (not (removable? grid x y))
    false))

(defn step-grid
  "Remove all the rolls of paper we can."
  [grid]
  (let [lx (count grid)
        ly (count (first grid))]
    (mapv (fn [x]
            (mapv (fn [y] (step grid x y))
              (range ly)))
      (range lx))))

(defn process-grid [grid]
  (let [next-grid (step-grid grid)]
    (if (= next-grid grid)
      grid
      (recur next-grid))))

(defn count-grid [grid]
  (count (filter identity (flatten grid))))

(defn part2 [grid]
  (- (count-grid grid)
    (count-grid (process-grid grid))))

(part2 sample)
(println (part2 input))
