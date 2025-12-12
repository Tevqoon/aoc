(ns day11
  (:require [clojure.string :as str]))

(defn parse-line [line]
  (let [[id cells] (str/split line #":")
        cells      (str/split (str/trim cells) #" ")]
    [id cells]))

(defn parse [input]
  (->>
    input
    str/trim
    str/split-lines
    (map parse-line)
    (into {})))

(def sample (parse "aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out"))
(def sample2 (parse "svr: aaa bbb
aaa: fft
fft: ccc
bbb: tty
tty: ccc
ccc: ddd eee
ddd: hub
hub: fff
eee: dac
dac: fff
fff: ggg hhh
ggg: out
hhh: out
"))
(def input (parse (slurp "input/day11.txt")))

(defn bfs [G end s]
  (loop [paths           [[s]]
         completed-paths []]
    (if-let [current (first paths)]
      (let [remaining (subvec paths 1)
            position  (peek current)]
        (if (= position end)
          (recur remaining (conj completed-paths current))
          (if-let [neighbors (seq (remove (set current) (get G position)))]
            (let [new-paths (map (fn [x] (conj current x)) neighbors)]
              (recur (into remaining new-paths) completed-paths))
            (recur remaining completed-paths))))
      completed-paths
      )))

(defn part1 [input]
(->> "you"
  (bfs input "out")
  count))

(part1 sample)
(println (part1 input))

(def count-paths
(memoize
  (fn [G from to]
    (if (= from to)
      1
      (reduce + 0 (map #(count-paths G % to) (get G from [])))))))

(defn part2 [G]
(let [s->f (count-paths G "svr" "fft")
      s->d (count-paths G "svr" "dac")
      f->d (count-paths G "fft" "dac")
      d->f (count-paths G "dac" "fft")
      d->o (count-paths G "dac" "out")
      f->o (count-paths G "fft" "out")]
  (+ (* s->f f->d d->o)
    (* s->d d->f f->o))))

(part2 sample2)
(println (part2 input))
