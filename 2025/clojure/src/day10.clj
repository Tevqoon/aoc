(ns day10
  (:require
    [clojure.string :as str]
    [clojure.math.combinatorics :as combo]))

(defn parse-button [cell]
  (let [len     (count cell)
        body    (subs cell 1 (dec len))
        numbers (str/split body #",")]
    (mapv parse-long numbers)))

(defn parse-lights [cell]
  (let [len  (count cell)
        body (subs cell 1 (dec len))]
    (set
      (for [[x ch] (map-indexed vector body)
            :when  (= ch \#)]
        x))))

(defn parse-joltages [cell]
  (let [len  (count cell)
        body (subs cell 1 (dec len))]
    (mapv parse-long (str/split body #","))))

(defn parse-line [line]
  (let [cells    (str/split line #" ")
        lights   (parse-lights (first cells))
        joltages (parse-joltages (last cells))
        buttons  (mapv parse-button (subvec cells 1 (dec (count cells))))]
    [lights buttons joltages]))

(defn parse [input]
  (->>
    input
    str/trim
    str/split-lines
    (mapv parse-line)))

(def sample (parse "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}"))
(def input (parse (slurp "input/day10.txt")))

(defn press [buttons]
  (->>
    buttons
    flatten
    (group-by identity)
    (filter (fn [[_ v]] (odd? (count v))))
    (map key)
    set))

(defn solve1 [[lights buttons joltages]]
  (->>
    buttons
    combo/subsets ; smallest to largest => first is ok
    (filter (fn [x] (= (press x) lights)))
    first))

(defn part1 [machines]
  (->>
    machines
    (map solve1)
    (map count)
    (apply +)))

(part1 sample)
(println (part1 input))

(defn press-joltage [joltages button]
  (let [new-joltages (reduce #(update %1 %2 dec) joltages button)]
    (if (some #(< % 0) new-joltages)
      nil
      new-joltages)))

(def find-joltage
  (memoize
    (fn [buttons joltages]
      (if (every? zero? joltages)
        0
        (if-let [next-joltages (seq (keep (partial press-joltage joltages) buttons))]
          (if-let [found (seq (keep (partial find-joltage buttons) next-joltages))]
            (inc (apply min found))
            nil)
          nil
          )))))

(defn solve2 [i [lights buttons joltages]]
  (println "Solving machine " i)
  (find-joltage buttons joltages))

(defn part2 [machines]
  (->>
    machines
    (map-indexed solve2)
    (apply +)))

(part2 sample)
;; (println (part2 input))

