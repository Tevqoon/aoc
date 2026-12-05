(ns day04
  (:require [clojure.string :as str]))


(defn parse
  "Using a set of coordinates in the second solution."
  [input]
  (let [lines (str/split-lines (str/trim input))]
    (set
      (for [[x row] (map-indexed vector lines)
            [y ch]  (map-indexed vector row)
            :when   (= ch \@)]
        [x y]))))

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

(def input (->> "../input/day04.txt" slurp parse))

(def neighbors
  (for [x     [-1 0 1]
        y     [-1 0 1]
        :when (not= [x y] [0 0])]
    [x y]))

(defn removable? [grid [x y]]
  (< (count (filter (fn [[dx dy]] (contains? grid [(+ x dx) (+ y dy)])) neighbors))
    4))

(defn part1 [grid]
  (count (filter (partial removable? grid) grid)))

(part1 sample)
(println (part1 input))

(defn step-grid [grid]
  (into #{} (filter (fn [cell] (not (removable? grid cell))) grid)))

(defn process-grid [grid]
  (let [next-grid (step-grid grid)]
    (if (= next-grid grid)
      grid
      (recur next-grid))))

(defn part2 [grid]
  (- (count grid) (count (process-grid grid))))

(part2 sample)
(time (part2 input))
